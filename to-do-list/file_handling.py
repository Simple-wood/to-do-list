from tkinter import filedialog, messagebox
import json

# JSON keys for storing task data
# Title represents the task name, Description is the details, Marked indicates completion status
VALID_KEYS = ["Title", "Description", "Marked"]
# File extension for to-do list files
LIST_EXTENSION = ".list"
# Default directory for saving/loading files
INITIAL_DIR = "entries"

# Tuple of file types for the file dialog
FILE_TYPES = (
    ('To-Do List Files', "*" + LIST_EXTENSION),
)

def display_error(popup_title, message):
    """Display an error message dialog to the user."""
    messagebox.showerror(popup_title, message)

def get_file_name():
    """Open a file dialog to select a to-do list file to load."""
    # filetypes takes a tuple as an argument
    file = filedialog.askopenfilename(title="Load a To-Do list", initialdir=INITIAL_DIR, filetypes=FILE_TYPES,) 

    if file == "":
        # The user hasn't selected a file
        display_error("Error", "File not selected")
        return None  # None signifies that we haven't received a valid file

    # Extract filename from the full path
    file_path = file.split("/")
    file_name = file_path[-1]  # Get the actual file name

    # Validate the file extension
    if file_name[-5:] != LIST_EXTENSION:
        display_error("Error", "Incorrect file type")
        return None
    else:
        return file_name[:-5]  # Return the name without the extension

def is_valid_json(json_data):
    """Check if the JSON data has all required fields with correct types."""
    # json_data is in dictionary form
    keys = json_data.keys() 
    valid = True

    # Verify all keys in the data are valid
    for key in keys:
        if key not in VALID_KEYS:
            valid = False
            break
    
    # Verify the Marked field is a boolean
    if valid:
        if json_data[VALID_KEYS[-1]] != True and json_data[VALID_KEYS[-1]] != False:
            # Marked is a flag that is either True or False
            valid = False

    return valid

def load_data(file_name):
    """Load task data from a file.
    
    Returns:
        List of [titles, descriptions, marked_status] or None if loading fails
    """
    valid = True
    titles = []
    descriptions = []
    marked = []

    file_path = "entries/" + file_name + LIST_EXTENSION
    try:
        with open(file_path, "r") as file:
            line = file.readline().strip()

            # Read each line (one JSON object per line)
            while line:
                try:
                    # Parse JSON line (preserves data types like booleans)
                    item = json.loads(line)
                except:
                    valid = False
                    break

                # Validate and extract data
                if is_valid_json(item):
                    titles.append(item[VALID_KEYS[0]])
                    descriptions.append(item[VALID_KEYS[1]])
                    marked.append(item[VALID_KEYS[2]])

                else:
                    valid = False
                    break

                line = file.readline().strip()

    except FileNotFoundError:
        valid = False
    
    if valid:
        return [titles, descriptions, marked]
    else:
        display_error("Error", "Invalid data/ file!")
        return None
    
def create_dict(title, description, marked):
    """Create a dictionary representing a single task entry."""
    file_entry = {
        "Title": title,
        "Description": description,
        "Marked": marked
    }

    return file_entry

def store_data(file_name, titles, descriptions, marked):
    """Save task data to a file.
    
    Each task is stored as a JSON object, one per line.
    """
    file_path = "entries/" + file_name +  LIST_EXTENSION

    if len(titles) == 0:
        display_error("Error", "Please enter a task!")
        return

    try:
        with open(file_path, "w") as  file:
            # Write each task as a JSON line
            for x in range(len(titles)):
                entry = create_dict(titles[x], descriptions[x], marked[x])
                # Convert to JSON (also converts Python booleans to JSON: True -> true)
                json_line = json.dumps(entry)

                file.write(json_line + "\n")

        messagebox.showinfo("Information", "File saved successfully!")
    except:
        display_error("Error", "File save failed!")