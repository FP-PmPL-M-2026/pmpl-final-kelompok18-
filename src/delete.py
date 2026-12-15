from features.storage import load_watchlist, save_watchlist


def delete_item(item_id):
    """Remove an item from the watchlist using its ID (R5)."""
    data = load_watchlist()
    for index, item in enumerate(data["items"]):
        if item["id"] == item_id:
            data["items"].pop(index)
            save_watchlist(data)
            print(f"Item {item_id} deleted")
            return True

    print(f"Item with ID {item_id} not found")
    return False
