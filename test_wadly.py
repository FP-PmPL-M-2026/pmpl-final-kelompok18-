import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import wadly


class TestWadly(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "watchlist.json"
        self.old_db = os.environ.get("WADLY_DB")
        os.environ["WADLY_DB"] = str(self.db_path)

    def tearDown(self):
        if self.old_db is None:
            os.environ.pop("WADLY_DB", None)
        else:
            os.environ["WADLY_DB"] = self.old_db
        self.tmp_dir.cleanup()

    def capture(self, func, *args, **kwargs):
        buf = io.StringIO()
        with redirect_stdout(buf):
            result = func(*args, **kwargs)
        return result, buf.getvalue().strip()

    def run_cli(self, *args):
        script = Path(__file__).resolve().parent / "wadly.py"
        return subprocess.run(
            [sys.executable, str(script), *args],
            capture_output=True,
            text=True,
            env=dict(os.environ, WADLY_DB=str(self.db_path)),
            check=False,
        )

    def test_add_and_auto_increment(self):
        ok, out = self.capture(wadly.add_item, "Clean Code", "book")
        self.assertTrue(ok)
        self.assertEqual(out, "Item 1 added: Clean Code (book)")

        ok, out = self.capture(wadly.add_item, "CS50 Intro", "video")
        self.assertTrue(ok)
        self.assertEqual(out, "Item 2 added: CS50 Intro (video)")

        # Delete item 2, then add item 3 -> ID must be 3 (never reused)
        self.capture(wadly.delete_item, 2)
        ok, out = self.capture(wadly.add_item, "Python Docs", "article")
        self.assertTrue(ok)
        self.assertEqual(out, "Item 3 added: Python Docs (article)")

        data = json.loads(self.db_path.read_text(encoding="utf-8"))
        self.assertEqual(data["last_id"], 3)
        self.assertEqual([item["id"] for item in data["items"]], [1, 3])

    def test_add_validation(self):
        ok, out = self.capture(wadly.add_item, "   ", "book")
        self.assertFalse(ok)
        self.assertEqual(out, "Title cannot be empty")

        ok, out = self.capture(wadly.add_item, "Clean Code", "podcast")
        self.assertFalse(ok)
        self.assertEqual(out, "Invalid type. Choose book, article, or video")

    def test_list_empty_and_table(self):
        ok, out = self.capture(wadly.list_items)
        self.assertTrue(ok)
        self.assertEqual(out, "Watchlist is empty")

        self.capture(wadly.add_item, "Clean Code", "book")
        self.capture(wadly.add_item, "CS50 Intro", "video")
        self.capture(wadly.update_status, 2, "completed")

        ok, out = self.capture(wadly.list_items)
        self.assertTrue(ok)
        expected = "\n".join(
            [
                "ID  Title       Type   Status",
                "1   Clean Code  book   Pending",
                "2   CS50 Intro  video  Completed",
            ]
        )
        self.assertEqual(out, expected)

    def test_update_status(self):
        self.capture(wadly.add_item, "Clean Code", "book")

        ok, out = self.capture(wadly.update_status, 1, "completed")
        self.assertTrue(ok)
        self.assertEqual(out, "Item 1 status updated to Completed")

        ok, out = self.capture(wadly.update_status, 99, "Pending")
        self.assertFalse(ok)
        self.assertEqual(out, "Item with ID 99 not found")

        ok, out = self.capture(wadly.update_status, 1, "done")
        self.assertFalse(ok)
        self.assertEqual(out, "Invalid status. Choose Pending or Completed")

    def test_filter_items(self):
        self.capture(wadly.add_item, "Clean Code", "book")
        self.capture(wadly.add_item, "CS50 Intro", "video")
        self.capture(wadly.update_status, 2, "Completed")

        ok, out = self.capture(wadly.filter_items, item_type="video")
        self.assertTrue(ok)
        self.assertIn("CS50 Intro", out)
        self.assertNotIn("Clean Code", out)

        ok, out = self.capture(wadly.filter_items, status="pending")
        self.assertTrue(ok)
        self.assertIn("Clean Code", out)
        self.assertNotIn("CS50 Intro", out)

        ok, out = self.capture(wadly.filter_items, item_type="article")
        self.assertTrue(ok)
        self.assertEqual(out, "No items match your filter")

    def test_delete_item(self):
        self.capture(wadly.add_item, "Clean Code", "book")

        ok, out = self.capture(wadly.delete_item, 1)
        self.assertTrue(ok)
        self.assertEqual(out, "Item 1 deleted")

        ok, out = self.capture(wadly.delete_item, 1)
        self.assertFalse(ok)
        self.assertEqual(out, "Item with ID 1 not found")

    def test_cli_exact_design_commands(self):
        res = self.run_cli("add", "Clean Code", "--type", "book")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "Item 1 added: Clean Code (book)")

        res = self.run_cli("add", "CS50 Intro", "--type", "video")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "Item 2 added: CS50 Intro (video)")

        res = self.run_cli("list")
        self.assertEqual(res.returncode, 0)
        self.assertIn("Clean Code", res.stdout)
        self.assertIn("CS50 Intro", res.stdout)

        res = self.run_cli("list", "--type", "video")
        self.assertEqual(res.returncode, 0)
        self.assertIn("CS50 Intro", res.stdout)
        self.assertNotIn("Clean Code", res.stdout)

        res = self.run_cli("status", "2", "completed")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "Item 2 status updated to Completed")

        res = self.run_cli("list", "--status", "pending")
        self.assertEqual(res.returncode, 0)
        self.assertIn("Clean Code", res.stdout)
        self.assertNotIn("CS50 Intro", res.stdout)

        res = self.run_cli("status", "abc", "Completed")
        self.assertEqual(res.returncode, 1)
        self.assertEqual(res.stdout.strip(), "Invalid ID. Please enter a number")

        res = self.run_cli("delete", "1")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "Item 1 deleted")


if __name__ == "__main__":
    unittest.main()
