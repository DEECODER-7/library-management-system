# 📚 Library Management System

A simple command-line Library Management System built using **pure Python** (no external libraries).
This project was built to practice Python fundamentals including OOP, file I/O, dictionaries, loops, conditionals, and more.

---

## 👨‍💻 Built By
**Your Name Here**
Python Developer (Fresher)
Built as a practice project for interview preparation.

---

## 📁 Project Structure

```
library_system/
│
├── models.py          → Book and Member class blueprints (OOP)
├── library.py         → Core Library engine (add, borrow, return)
├── data_handler.py    → Save and load data using JSON (File I/O)
├── main.py            → Front desk CLI menu (user interaction)
├── library_data.json  → Auto-created file that stores all data
└── README.md          → This file (project description)
```

---

## 🚀 How To Run This Project

### Step 1 — Make sure Python is installed
Open your terminal or PyCharm terminal and type:
```
python --version
```
You should see something like `Python 3.10.x` or higher.
If not, download Python from https://www.python.org/downloads/

### Step 2 — Open the project in PyCharm
- Open PyCharm
- Click **Open**
- Select the `library_system` folder

### Step 3 — Run the project
- Right-click on `main.py` in the left sidebar
- Click **Run 'main'**
- The menu will appear in the terminal at the bottom of PyCharm

---

## 🎮 How To Use It

When you run the project, you will see this menu:

```
=============================
   WELCOME TO MY LIBRARY
=============================
1. Add a Book
2. Add a Member
3. Borrow a Book
4. Return a Book
5. Show All Books
6. Show All Members
0. Exit
=============================
```

### Example Walkthrough:

| Step | You Type | What Happens |
|------|----------|--------------|
| Choose option | `1` | Asks you for book details |
| Book ID | `B1` | Sets the book's unique ID |
| Title | `Harry Potter` | Sets the book title |
| Author | `J.K. Rowling` | Sets the author name |
| Copies | `3` | Adds 3 copies to the shelf |
| Choose option | `2` | Asks you for member details |
| Member ID | `M1` | Sets the member's unique ID |
| Name | `Arjun` | Registers the member |
| Choose option | `3` | Borrow a book |
| Member ID | `M1` | Who is borrowing |
| Book ID | `B1` | Which book they want |
| Choose option | `5` | Shows all books with available copies |
| Choose option | `0` | Saves and exits cleanly |

---

## 💾 Data Persistence

All data is automatically saved to `library_data.json` every time you:
- Add a book
- Add a member
- Borrow a book
- Return a book

This means **closing and reopening the project will NOT lose your data.**
The library remembers everything.

---

## 🧠 Python Concepts Covered

| Concept | Where It Is Used |
|--------|-----------------|
| Classes and Objects (OOP) | `models.py` — Book and Member |
| `__init__` and `__str__` | `models.py` — Blueprint and display |
| Dictionaries | `library.py` — books{} and members{} |
| Lists | `models.py` — borrowed_books list |
| Conditionals (if/else) | `library.py` — borrow and return logic |
| Loops (while, for) | `main.py` — menu loop and display loops |
| Functions | All files — organized, reusable blocks |
| File I/O (read/write) | `data_handler.py` — JSON save and load |
| Import / Modules | Every file imports from another |
| try / except | `data_handler.py` — handles corrupted files |
| f-strings | Throughout — clean string formatting |
| Ternary expression | `main.py` — default copies value |
| `if __name__ == "__main__"` | `main.py` — proper entry point |
| Context Manager (with open) | `data_handler.py` — safe file handling |

---

## ⚠️ Error Handling

The system handles the following errors gracefully (no crashes):

- Trying to borrow a book that does not exist
- Trying to borrow a book with no available copies
- Trying to return a book the member never borrowed
- Corrupted or missing `library_data.json` file

---

## 🔮 Future Improvements (Things I Can Add Next)

- Search books by title or author
- Fine calculator for late returns
- Member borrowing history report
- Unit tests using Python's built-in `unittest` module
- A simple GUI using Python's built-in `tkinter`

---

## 📝 Notes

- This project uses **zero external libraries** — only Python's built-in modules (`json`, `os`)
- Tested on Python 3.10+
- Built and run using **PyCharm Community Edition**