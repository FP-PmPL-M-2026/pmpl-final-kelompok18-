from features.storage import (
    VALID_TYPES,
    load_watchlist,
    normalize_status,
    print_table,
)


def list_items():
    """Retrieve and display all saved watchlist items (R2)."""
    data = load_watchlist()
    items = data["items"]

    if len(items) == 0:
        print("Watchlist is empty")
        return True

    print_table(items)
    return True


def filter_items(item_type=None, status=None):
    """Filter watchlist items by type or completion status (R4)."""
    clean_type = None
    if item_type is not None:
        clean_type = item_type.strip().lower()
        if clean_type not in VALID_TYPES:
            print("Invalid type. Choose book, article, or video")
            return False

    clean_status = None
    if status is not None:
        clean_status = normalize_status(status)
        if clean_status is None:
            print("Invalid status. Choose Pending or Completed")
            return False

    data = load_watchlist()
    filtered = []
    for item in data["items"]:
        if clean_type is not None and item["type"] != clean_type:
            continue
        if clean_status is not None and item["status"] != clean_status:
            continue
        filtered.append(item)

    if len(filtered) == 0:
        print("No items match your filter")
        return True

    print_table(filtered)
    return True
