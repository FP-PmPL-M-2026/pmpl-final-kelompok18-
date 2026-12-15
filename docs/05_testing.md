## 05. Testing

Black-box testing was used to verify that the system meets all functional requirements, non-functional requirements, and input validation rules. The following tests cover normal operation, error handling, and edge-case failures.
| ID | Req. | Input | Expected Result | Actual Result | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| T1 | R1 | `wadly add "Clean Code" --type book` | Item saved to `watchlist.json` with ID `1`, status `Pending`, and message `"Item 1 added: Clean Code (book)"` shown | Item saved to `watchlist.json` with ID `1`, status `Pending`, and `"Item 1 added: Clean Code (book)"` shown | Success |
| T2 | R1 | `wadly add "   " --type book` | Error message `"Title cannot be empty"` shown and item not saved | `"Title cannot be empty"` shown and item not saved | Success |
| T3 | R1 | `wadly add "Clean Code" --type podcast` | Error message `"Invalid type. Choose book, article, or video"` shown and item not saved | `"Invalid type. Choose book, article, or video"` shown and item not saved | Success |
| T4 | R2 | `wadly list` *(when empty)* | Message `"Watchlist is empty"` shown | `"Watchlist is empty"` shown | Success |
| T5 | R2 | `wadly list` *(with saved items)* | All saved items displayed as a formatted table with `ID`, `Title`, `Type`, and `Status` columns | Formatted table with `ID`, `Title`, `Type`, and `Status` columns displayed | Success |
| T6 | R3 | `wadly status 2 completed` | Item `2` status updated to `Completed` in `watchlist.json` and `"Item 2 status updated to Completed"` shown | Item `2` status updated to `Completed` and `"Item 2 status updated to Completed"` shown | Success |
| T7 | R3 | `wadly status 2 done` | Error message `"Invalid status. Choose Pending or Completed"` shown | `"Invalid status. Choose Pending or Completed"` shown | Success |
| T8 | R3 | `wadly status 99 completed` | Error message `"Item with ID 99 not found"` shown | `"Item with ID 99 not found"` shown | Success |
| T9 | R3, R5 | `wadly status abc completed` | Error message `"Invalid ID. Please enter a number"` shown | `"Invalid ID. Please enter a number"` shown | Success |
| T10 | R4 | `wadly list --type video` | Only items with type `video` displayed in the table | Only matching `video` items displayed in the table | Success |
| T11 | R4 | `wadly list --status pending` | Only items with status `Pending` displayed in the table | Only matching `Pending` items displayed in the table | Success |
| T12 | R4 | `wadly list --type article` *(no matching items)* | Message `"No items match your filter"` shown | `"No items match your filter"` shown | Success |
| T13 | R4 | `wadly list --type audio` | Error message `"Invalid type. Choose book, article, or video"` shown | `"Invalid type. Choose book, article, or video"` shown | Success |
| T14 | R4 | `wadly list --status unknown` | Error message `"Invalid status. Choose Pending or Completed"` shown | `"Invalid status. Choose Pending or Completed"` shown | Success |
| T15 | R5 | `wadly delete 1` | Item `1` removed from `watchlist.json` (ID never reused) and `"Item 1 deleted"` shown | Item `1` removed from `watchlist.json` and `"Item 1 deleted"` shown | Success |
| T16 | R5 | `wadly delete 99` | Error message `"Item with ID 99 not found"` shown | `"Item with ID 99 not found"` shown | Success |
| T17 | R1 | `wadly add "Clean Code"` *(omitting `--type`)* | Error message `"Invalid type. Choose book, article, or video"` shown | `argparse` outputs `"wadly add: error: the following arguments are required: --type"` instead of the domain validation message | Fail |
| T18 | R2 | `wadly list` *(when `watchlist.json` contains corrupted JSON `{bad json`)* | Friendly error message shown without crashing | Unhandled `json.decoder.JSONDecodeError` traceback printed and app crashes | Fail |
