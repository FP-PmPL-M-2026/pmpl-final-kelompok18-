from features.storage import load_watchlist, normalize_status, save_watchlist


def update_status(item_id, status):
    """Update an item's status between Pending and Completed (R3)."""
    clean_status = normalize_status(status)
    if clean_status is None:
        print("Invalid status. Choose Pending or Completed")
        return False

    data = load_watchlist()
    for item in data["items"]:
        if item["id"] == item_id:
            item["status"] = clean_status
            save_watchlist(data)
            print(f"Item {item_id} status updated to {clean_status}")
            return True

    print(f"Item with ID {item_id} not found")
    return False
