# Use Cases: WadLy

<img width="720" height="366" alt="usecase" src="usecaseimg.jpeg" />

## UC1: Add Item
- **Actor:** Student
- **Requirement:** R1
- **Main steps:**
  1. User types `add <title> <type>`
  2. App validates the title and type (`book`, `article`, or `video`)
  3. App saves the new item with status `"Pending"` and assigns a unique ID
  4. App shows `"Item <id> added: <title> (<type>)"`
- **Wrong input:**
  - Empty title: app shows `"Title cannot be empty"`
  - Invalid type: app shows `"Invalid type. Choose book, article, or video"`

## UC2: View Watchlist
- **Actor:** Student
- **Requirement:** R2
- **Main steps:**
  1. User types `list`
  2. App retrieves all saved watchlist items
  3. App displays each item's ID, title, type, and status
- **Empty watchlist:**
  - No items saved: app shows `"Watchlist is empty"`

## UC3: Update Status
- **Actor:** Student
- **Requirement:** R3
- **Main steps:**
  1. User types `status <id> <Pending|Completed>`
  2. App finds the item by its ID
  3. App updates the item's status to `"Pending"` or `"Completed"`
  4. App shows `"Item <id> status updated to <status>"`
- **Wrong input:**
  - ID not found: app shows `"Item with ID <id> not found"`
  - Invalid status: app shows `"Invalid status. Choose Pending or Completed"`

## UC4: Filter Watchlist
- **Actor:** Student
- **Requirement:** R4
- **Extends:** UC2 (View Watchlist)
- **Main steps:**
  1. User types `filter <type|status>`
  2. App filters saved items matching the specified type or completion status
  3. App displays the matching items' ID, title, type, and status
- **Wrong input / No match:**
  - Invalid filter keyword: app shows `"Invalid filter. Use book, article, video, Pending, or Completed"`
  - No matching items: app shows `"No items match your filter"`

## UC5: Delete Item
- **Actor:** Student
- **Requirement:** R5
- **Main steps:**
  1. User types `delete <id>`
  2. App finds the item by its ID
  3. App removes the item from the watchlist
  4. App shows `"Item <id> deleted"`
- **Wrong input:**
  - ID not found: app shows `"Item with ID <id> not found"`
