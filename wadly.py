import argparse
import sys

from features.add import add_item
from features.delete import delete_item
from features.list import filter_items, list_items
from features.status import update_status
from features.storage import load_watchlist, save_watchlist


def parse_item_id(raw_id):
    """Parse item ID string as an integer or exit with a clear message."""
    try:
        return int(raw_id)
    except ValueError:
        print("Invalid ID. Please enter a number")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        prog="wadly",
        description="WadLy - Simple CLI Watchlist",
    )
    subparsers = parser.add_subparsers(dest="command")

    # wadly add <title> --type <type>
    add_parser = subparsers.add_parser("add", help="Add a new watchlist item")
    add_parser.add_argument("title", help="Item title")
    add_parser.add_argument(
        "--type", dest="item_type", required=True, help="book, article, or video"
    )

    # wadly list [--type <type>] [--status <status>]
    list_parser = subparsers.add_parser("list", help="Show saved watchlist items")
    list_parser.add_argument("--type", dest="item_type", default=None, help="Filter by type")
    list_parser.add_argument("--status", dest="status", default=None, help="Filter by status")

    # wadly status <id> <status>
    status_parser = subparsers.add_parser("status", help="Update an item's status")
    status_parser.add_argument("id", help="Item ID")
    status_parser.add_argument("status", help="Pending or Completed")

    # wadly delete <id>
    delete_parser = subparsers.add_parser("delete", help="Delete an item by its ID")
    delete_parser.add_argument("id", help="Item ID")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    if args.command == "add":
        ok = add_item(args.title, args.item_type)
        sys.exit(0 if ok else 1)

    elif args.command == "list":
        if args.item_type is not None or args.status is not None:
            ok = filter_items(item_type=args.item_type, status=args.status)
        else:
            ok = list_items()
        sys.exit(0 if ok else 1)

    elif args.command == "status":
        item_id = parse_item_id(args.id)
        ok = update_status(item_id, args.status)
        sys.exit(0 if ok else 1)

    elif args.command == "delete":
        item_id = parse_item_id(args.id)
        ok = delete_item(item_id)
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
