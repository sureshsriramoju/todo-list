# 📝 To-Do List (Python CLI)

A simple command-line **to-do list manager** built in Python.  
Tasks are stored in a text file (`tasks.txt`) so they persist between runs.

## Features
- ➕ Add new tasks
- 👀 View all tasks with numbering
- ✅ Mark tasks as complete
- ❌ Delete tasks
- 💾 Persistent storage in `tasks.txt`

## How It Works
- Tasks are saved in `tasks.txt` with a status indicator:
  - `[ ]` → Pending
  - `[x]` → Completed
- The program loads tasks automatically when you start.

## Usage
Run the program in your terminal:
```bash
python main.py
