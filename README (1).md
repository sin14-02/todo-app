<!-- # Todo List Application

A simple command-line todo list application written in Python that allows you to manage your tasks efficiently.

## Features

- **View Tasks**: Display all your current tasks in a numbered list
- **Add Tasks**: Add new tasks to your todo list
- **Remove Tasks**: Remove completed or unwanted tasks by their number
- **Persistent Storage**: Tasks are automatically saved to a file and persist between sessions
- **User-Friendly Interface**: Simple menu-driven interface for easy navigation

## Requirements

- Python 3.x
- No additional dependencies required (uses only built-in Python modules)

## Installation

1. Clone or download this repository
2. Ensure you have Python 3.x installed on your system
3. No additional installation steps required

## Usage

Run the application using Python:

```bash
python Todo.py
```

### Menu Options

When you run the application, you'll see a menu with the following options:

1. **View tasks** - Display all current tasks
2. **Add a task** - Add a new task to your list
3. **Remove a task** - Remove a task by selecting its number
4. **Exit** - Close the application

### Example Usage

```
====== To-Do List Menu ======
1. View tasks
2. Add a task
3. Remove a task
4. Exit
Choose an option (1-4): 2
Enter the new task: Buy groceries
 Task added: Buy groceries
```

## File Structure

- `Todo.py` - Main application file containing all the functionality
- `tasks.txt` - Automatically created file that stores your tasks (created when you add your first task)

## How It Works

The application uses a simple text file (`tasks.txt`) to store tasks persistently. Each task is stored on a separate line, and the file is automatically created when you add your first task.

### Key Functions

- `load_tasks()` - Loads tasks from the storage file
- `save_tasks()` - Saves tasks to the storage file
- `add_task()` - Handles adding new tasks
- `remove_task()` - Handles removing existing tasks
- `view_tasks()` - Displays all current tasks
- `menu()` - Shows the main menu options
- `main()` - Main application loop

## Error Handling

The application includes error handling for:
- Missing task file (automatically creates one)
- Invalid input when removing tasks
- Empty task lists
- Invalid menu selections

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## License

This project is open source and available under the MIT License. -->