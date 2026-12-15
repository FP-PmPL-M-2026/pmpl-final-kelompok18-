# Design: WadLy

## Architecture
Three-layer architecture:
- **CLI:** Reads user commands and prints formatted output
- **WatchlistService:** Handles business logic, ID auto-increment, and input validation (R1–R5)
- **Storage:** Reads from and writes to `watchlist.json`

## Commands
| Command | What it does | Example |
| :--- | :--- | :--- |
| `wadly add <title> --type <type>` | Add a new watchlist item (`book`, `article`, or `video`) | `wadly add "Clean Code" --type book` |
| `wadly list` | Show all saved watchlist items | `wadly list` |
| `wadly list --type <type>` | Filter watchlist items by type | `wadly list --type video` |
| `wadly list --status <status>` | Filter watchlist items by completion status | `wadly list --status pending` |
| `wadly status <id> <status>` | Update an item's status (`Pending` or `Completed`) | `wadly status 3 completed` |
| `wadly delete <id>` | Delete an item from the watchlist by its ID | `wadly delete 3` |

### Example CLI Output (`wadly list`)
```text
ID  Title        Type    Status
1   Clean Code   book    Pending
2   CS50 Intro   video   Completed
```

## Data Storage
Watchlist items are saved in `watchlist.json` with an auto-incrementing `id` (never reused after deletion):
```json
{
  "last_id": 2,
  "items": [
    {
      "id": 1,
      "title": "Clean Code",
      "type": "book",
      "status": "Pending"
    },
    {
      "id": 2,
      "title": "CS50 Intro",
      "type": "video",
      "status": "Completed"
    }
  ]
}
```

## Code Structure
| Function | Job | Req |
| :--- | :--- | :--- |
| `add_item(title, item_type)` | Validate input, assign next ID, and add a new item | R1 |
| `list_items()` | Retrieve and display all saved watchlist items | R2 |
| `update_status(item_id, status)` | Update an item's status between `Pending` and `Completed` | R3 |
| `filter_items(item_type, status)` | Filter watchlist items by type or completion status | R4 |
| `delete_item(item_id)` | Remove an item from the watchlist using its ID | R5 |
| `load_watchlist()` | Read data from `watchlist.json` | R2, R4 |
| `save_watchlist(data)` | Write updated watchlist data to `watchlist.json` | R1, R3, R5 |
