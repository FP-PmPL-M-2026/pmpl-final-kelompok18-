import json
import os

FILE_NAME = "watchlist.json"
VALID_TYPES = ["book", "article", "video"]
VALID_STATUSES = ["Pending", "Completed"]


def get_file_path():
    """Return the watchlist JSON file path."""
    return os.environ.get("WADLY_DB", FILE_NAME)


def load_watchlist():
    """Read data from watchlist.json."""
    path = get_file_path()
    if not os.path.exists(path):
        return {"last_id": 0, "items": []}

    with open(path, "r", encoding="utf-8") as file:
        content = file.read().strip()
        if not content:
            return {"last_id": 0, "items": []}
        return json.loads(content)


def save_watchlist(data):
    """Write updated watchlist data to watchlist.json."""
    path = get_file_path()
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def normalize_status(status):
    """Normalize status input to Pending or Completed, or return None if invalid."""
    if not status:
        return None
    text = status.strip().lower()
    if text == "pending":
        return "Pending"
    if text == "completed":
        return "Completed"
    return None


def print_table(items):
    """Convert JSON watchlist items into a formatted table."""
    id_width = max([len("ID")] + [len(str(item["id"])) for item in items])
    title_width = max([len("Title")] + [len(item["title"]) for item in items])
    type_width = max([len("Type")] + [len(item["type"]) for item in items])

    header = (
        f"{'ID'.ljust(id_width)}  "
        f"{'Title'.ljust(title_width)}  "
        f"{'Type'.ljust(type_width)}  "
        f"Status"
    )
    print(header)

    for item in items:
        row = (
            f"{str(item['id']).ljust(id_width)}  "
            f"{item['title'].ljust(title_width)}  "
            f"{item['type'].ljust(type_width)}  "
            f"{item['status']}"
        )
        print(row)
