# Task 7 - SQL Assignment

Mechatronics Practical Programming course assignment (Dr. Tal Alon).

- **Part A (`part_a/`)**: SQL `SELECT` queries on the `Chinook.sqlite` database (`chinook_queries.sql`) and the Word submission document with query results (`Part_A_Chinook_Answers.docx`).
- **Part B (`database.py`, `main.py`, `style.qss`)**: Python + SQLite abstraction (`Database` class with parameterized queries) and a PySide6 GUI for searching, adding, updating, and deleting contacts in `contacts.db`.

![Contacts Manager Screenshot](images/screenshot.png)

## Project Files

- `database.py` — `Database` class containing all SQLite and SQL logic (using `?` placeholders to prevent SQL injection).
- `main.py` — PySide6 GUI (`ContactsWindow`) that communicates with the database exclusively through `Database`.
- `about.py` — `AboutWindow` dialog showing author details, LinkedIn, and the GitHub repository link.
- `style.qss` — Qt Style Sheet for the application's visual theme.
- `contacts.db` — SQLite contacts database (500 sample contacts).
- `part_a/chinook_queries.sql` — All 7 SQL queries for Part A on `Chinook.sqlite`.
- `part_a/Part_A_Chinook_Answers.docx` — Word document with the queries, result screenshots, and explanations.
- `pyproject.toml`, `uv.lock`, `.python-version` — Environment configuration managed with `uv`.

## Run It

```bash
git clone https://github.com/guycohen2444/task-7.git
cd task-7
uv sync
uv run main.py
```

To run the `Database` unit tests (in-memory SQLite):

```bash
uv run database.py
```
