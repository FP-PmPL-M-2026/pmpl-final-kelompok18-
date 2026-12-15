# pmpl-final--Kelompok18-
A lightweight terminal Python Command Line Interface (CLI) application **WadLy** for a person to manage their books, articles, and videos watchlist .

## Requirements & Setup
- **Python**: Python 3.10 or newer (tested on Python 3.14.6)
- **Dependencies**: None (uses only the Python standard library: `argparse`, `json`, `os`, `sys`)
- **Storage**: Data is stored automatically in `watchlist.json` in the current working directory (you can override the file path with the `WADLY_DB` environment variable if needed).
Clone the repository and move into the project folder:
```bash
git clone https://github.com/FP-PmPL-M-2026/pmpl-final-kelompok18-.git
cd pmpl-final-kelompok18-/src
python wadly.py --help
```

## How to Run
### Using Python (Windows, macOS, Linux)
```bash
python wadly.py --help
python wadly.py list
```
### Using Python directly
> On macOS or Linux, use `python3` if `python` is not mapped to Python 3.

### Using the Windows Launcher (`wadly.cmd`)
On Windows, you can also run commands with `wadly.cmd`:

```powershell
.\wadly.cmd --help
.\wadly.cmd list
```
### Running Tests
```bash
python -m unittest discover -s . -p "test_*.py" -v
```
## Usage
| Command | What it does | Example |
| :--- | :--- | :--- |
| `wadly add <title> --type <type>` | Add a new watchlist item (`book`, `article`, or `video`) | `python wadly.py add "Clean Code" --type book` |
| `wadly list` | Show all saved watchlist items | `python wadly.py list` |
| `wadly list --type <type>` | Filter watchlist items by type | `python wadly.py list --type video` |
| `wadly list --status <status>` | Filter watchlist items by completion status | `python wadly.py list --status pending` |
| `wadly status <id> <status>` | Update an item's status (`Pending` or `Completed`) | `python wadly.py status 1 completed` |
| `wadly delete <id>` | Delete an item from the watchlist by its ID | `python wadly.py delete 1` |


### Example Workflow
```bash
python wadly.py add "Clean Code" --type book
# Item 1 added: Clean Code (book)
python wadly.py add "CS50 Intro" --type video
# Item 2 added: CS50 Intro (video)
python wadly.py status 2 completed
# Item 2 status updated to Completed
python wadly.py list
# ID  Title       Type   Status
# 1   Clean Code  book   Pending
# 2   CS50 Intro  video  Completed
python wadly.py list --type video
# ID  Title       Type   Status
# 2   CS50 Intro  video  Completed
python wadly.py delete 1
# Item 1 deleted
```
### Input Rules
- **Title**: Cannot be empty or whitespace only (`Title cannot be empty`).
- **Type**: Must be `book`, `article`, or `video` (`Invalid type. Choose book, article, or video`).
- **Status**: Must be `Pending` or `Completed`, case-insensitive (`Invalid status. Choose Pending or Completed`).
- **ID**: Must be an existing integer ID (`Invalid ID. Please enter a number` or `Item with ID <id> not found`).
