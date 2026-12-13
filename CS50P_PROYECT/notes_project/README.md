# Notes App
#### Video Demo:  <https://www.youtube.com/watch?v=LR9eGymkUz4>
#### Description:

A command-line note-taking application that allows users to create, read, update, and delete notes stored in a CSV file. The application features an interactive interface with table-formatted notes.

## Design Choices
- When I first created the project, I didn't use CSV. The program didn't save the notes, which might have been acceptable for practicing CS50P concepts, but it wouldn't have been particularly useful since users would lose their notes unless they kept the program running constantly.

- This limitation led me to implement file I/O for data persistence. However, combining this with my decision to use a Notes class made testing more challenging. Many core functions were encapsulated within the class, and CSV storage inherently complicates testing compared to temporary data structures. As a result, the current test suite focuses on fundamental operations.

## Features
- **Add Notes**: Create new notes with unique titles.
- **Remove Notes**: Delete individual notes or clear all entries.
- **Update Notes**: Modify existing note content.
- **Tabular Display**: View notes in an organized table format.
- **Persistent Storage**: Data is saved to `notes.csv` for persistence between sessions.

## Files
1. **project.py**:
   - `Notes` class handles operations with CSV storage.
   - Functions like `home()` and `buttons()` manage the user interface.
   - Uses `tabulate` for table formatting and `cowsay` for exit messages.
2. **test_project.py**: Contains unit tests (pytest).
   - Tests CSV data clearing, data listing, and input handling.
3. **notes.csv**: Saves written notes.
4. **requirements.txt**: Lists all required libraries.

## Code Structure
- **main()**: Central loop directing to actions based on buttons (user input).
- **home()**: Displays current notes and action menu, returning the user's choice.
- **Notes Class Methods**:
  - `add_note()`: Appends new notes after validating title uniqueness.
  - `remove_note()`: Deletes a note by title.
  - `update()`: Edits an existing note's content.
  - `open_notes()`: Prints all notes in a grid format.

## Testing
- `test_remove_all_notes()`: Verifies the CSV file is reset to headers only.
- `test_list_data()`: Checks correct parsing of CSV data into a list of dictionaries.
- `test_home_after_remove_all()`: Simulates user input to validate menu interaction.

## Required Libraries
- pip install cowsay
- pip install tabulate
