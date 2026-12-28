# Personal Journal Manager

A simple, menu-driven Python application for writing, viewing, searching, and deleting personal journal entries. Entries are stored locally in a text file with a date and time.

## Features

- Add a new journal entry with an automatic timestamp.
- View all saved entries.
- Search entries by keyword or date (case-insensitive).
- Delete all entries after confirmation.
- Handle missing files, permission errors, and invalid menu choices.

## Requirements

- Python 3
- No external packages are required.

## Getting started

1. Save the Python code as `journal_manager.py`.
2. Open a terminal in the project directory.
3. Run:

   ```bash
   python3 journal_manager.py
   ```

   On Windows, you can also use `python journal_manager.py`.

## Menu options

```text
1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit
```

Enter the corresponding number at the prompt. When deleting entries, type `yes` to confirm or any other response to cancel.

## Example entry

```text
Date and Time: 2026-12-28 23:39:14
Entry: Today was a productive day. I learned about file handling in python
----------------------------------------
```

## Project screenshot

![Personal Journal Manager terminal output showing adding, viewing, searching, deleting, and exiting](output.png)

## Data storage

The program uses `journal.txt` in the current working directory. It creates the file when the first entry is added. Deleting all entries removes the file, so a new entry must be added before viewing or searching again. Keep a backup if you want to retain your entries.

## How it works

The `JournalManager` class contains methods for adding, viewing, searching, and deleting entries, along with the main menu loop. The application uses Python's built-in file handling, `os`, and `datetime` modules.
