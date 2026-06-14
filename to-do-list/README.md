# To-Do List Application

A simple Pygame-based to-do list application with a graphical user interface for managing tasks and saving them to local files.

## Features

- **Create & Manage Tasks**: Add new tasks with names and descriptions
- **Mark Tasks Complete**: Tick tasks as done with visual indicators
- **Persistent Storage**: Save and load task lists to/from `.list` files
- **Multi-line Support**: Supports task descriptions with automatic text wrapping
- **Keyboard & Mouse Input**: Full keyboard support for text entry and arrow keys for navigation
- **Scrollable Interface**: Browse large task lists with smooth scrolling

## Requirements

- Python 3.12.7
- pygame 2.6.1


## Usage

- **New List**: Create a new task list
- **Load List**: Open an existing `.list` file from the `entries/` folder
- **New Task**: Add a new task with name and description
- **Mark Complete**: Click the checkbox to mark tasks as done
- **View Details**: Click "More" to view full task description
- **Delete**: Click the X button to remove tasks
- **Save**: Save your list with a custom filename

## Project Structure

```
├── main.py                # Application entry point
├── menu.py               # Menu screens and navigation
├── button.py             # Custom button and input field classes
├── panel.py              # Display panel classes
├── file_handling.py      # File I/O and data persistence
├── constants.py          
└── entries/              # Folder for saving task lists (.list files)
```

## Notes

- This project was built from scratch with custom UI elements using Pygame, providing a learning experience in GUI development