from features.storage import VALID_TYPES, load_watchlist, save_watchlist


def add_item(title, item_type):
    """Validate input, assign next ID, and add a new item (R1)."""
    clean_title = title.strip() if title else ""
    if clean_title == "":
        print("Title cannot be empty")
        return False

    clean_type = item_type.strip().lower() if item_type else ""
    if clean_type not in VALID_TYPES:
        print("Invalid type. Choose book, article, or video")
        return False

    data = load_watchlist()
    data["last_id"] += 1
    new_item = {
        "id": data["last_id"],
        "title": clean_title,
        "type": clean_type,
        "status": "Pending",
    }
    data["items"].append(new_item)
    save_watchlist(data)

    print(f"Item {new_item['id']} added: {new_item['title']} ({new_item['type']})")
    return True
