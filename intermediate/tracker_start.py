# =============================================================================
# OU Study Tracker — Starter File
# Future Tech Collaborative / OU Computing & IT
# =============================================================================
#
# Your task: Complete each function below by following the tutorial.
# Read every comment carefully before writing any code.
#
# Do not skip ahead. Work through Stage 1 of the tutorial first,
# then come back and complete Tasks 1.2 through 1.6.
#
# When you are done, your program should:
#   - Show a menu with options
#   - Let the user log a study session
#   - Show study progress by module
#   - Save data so it is not lost when the program closes
#   - Keep running until the user chooses to exit
#
# Run your file at any point with:
#   python3 tracker_starter.py
#
# =============================================================================

import json
import os
from datetime import date

# The name of the file where your data will be saved
DATA_FILE = "study_data.json"


# =============================================================================
# STAGE 2 — DATA STORAGE
# Complete load_data and save_data first.
# These handle reading from and writing to your JSON file.
# =============================================================================

def load_data():
    """
    Load existing study data from the JSON file.

    If the file exists: open it, read the JSON, and return the data.
    If the file does not exist yet: return a fresh empty structure.

    The data structure looks like this:
        {
            "sessions": [],
            "goals": {}
        }

    Returns:
        A dictionary with "sessions" (list) and "goals" (dict) keys.

    Hints:
        - Use os.path.exists() to check if the file exists
        - Use open() with "r" mode to read a file
        - Use json.load() to convert the file contents to a Python object
        - If the file does not exist, return the empty structure above
    """
    # YOUR CODE HERE
    pass


def save_data(data):
    """
    Save the study data dictionary to the JSON file.

    Parameters:
        data (dict): The full data dictionary to save.

    Hints:
        - Use open() with "w" mode to write a file
        - Use json.dump() to convert the Python object to JSON
        - Add indent=2 to json.dump() so the file is human-readable
    """
    # YOUR CODE HERE
    pass


# =============================================================================
# STAGE 1 — CORE FUNCTIONS
# Complete these functions to build the working command line tool.
# =============================================================================

def log_session(data):
    """
    Ask the user for study session details and save the session.

    This function should:
        1. Print a section header like "── Log Session ──"
        2. Ask for the module name (e.g. TM111)
        3. Ask for the duration in minutes
        4. Ask for optional notes (pressing Enter skips this)
        5. Convert the duration to an integer
        6. Handle invalid input — what if the user types letters?
        7. Create a session dictionary with: module, duration_minutes,
           notes, and today's date (use str(date.today()))
        8. Add the session to data["sessions"]
        9. Save the updated data using save_data()
        10. Print a confirmation message

    Parameters:
        data (dict): The full study data dictionary.

    Hints:
        - Use input() to collect each value
        - Use .strip() to remove extra whitespace
        - Use .upper() to make module names consistent (tm111 → TM111)
        - Use int() to convert the duration string to a number
        - Use a try/except block to handle cases where duration is not a number
        - Use data["sessions"].append(session) to add the new session
    """
    # YOUR CODE HERE
    pass


def show_progress(data):
    """
    Display total study time grouped by module.

    This function should:
        1. Print a section header like "── Your Progress ──"
        2. Check if there are any sessions — if not, say so and return
        3. Loop through all sessions and total the minutes per module
        4. Display each module with its total hours and minutes
        5. Display a grand total at the bottom

    Parameters:
        data (dict): The full study data dictionary.

    Example output:
        ── Your Progress ──────────────────
        Module          Total
        ──────────────────────────────────
        TM111           3h 15m  (195 mins)
        TM254           2h 15m  (135 mins)
        ──────────────────────────────────
        TOTAL           5h 30m  (330 mins)

    Hints:
        - Use a dictionary to accumulate totals: totals = {}
        - Use the // operator for integer division (195 // 60 = 3)
        - Use the % operator for remainder (195 % 60 = 15)
        - Use f-strings to format the output neatly
        - f"{module:<15}" left-aligns the module name in 15 characters
    """
    # YOUR CODE HERE
    pass


def show_history(data):
    """
    Display the most recent 10 study sessions.

    This function should:
        1. Print a section header
        2. Check if there are any sessions — if not, say so and return
        3. Get the last 10 sessions (most recent first)
        4. Display each session with: date, module, duration, notes

    Parameters:
        data (dict): The full study data dictionary.

    Hints:
        - Use data["sessions"][-10:] to get the last 10 items
        - Use [::-1] to reverse a list so newest appears first
        - Use "—" for sessions with no notes
    """
    # YOUR CODE HERE
    pass


def set_goal(data):
    """
    Set a weekly study goal for a module.

    This function should:
        1. Ask for the module name
        2. Ask for the target hours per week
        3. Save the goal in data["goals"] using the module as the key
        4. Save the updated data
        5. Print a confirmation

    Parameters:
        data (dict): The full study data dictionary.

    Example:
        data["goals"]["TM111"] = 5.0
        means: study TM111 for 5 hours per week

    Hints:
        - Use float() to convert the hours input to a decimal number
        - Handle invalid input with try/except
    """
    # YOUR CODE HERE
    pass


def show_goals(data):
    """
    Display weekly goal progress for each module that has a goal set.

    This function should:
        1. Print a section header
        2. Check if any goals exist — if not, say so and return
        3. Calculate how many minutes have been studied THIS WEEK
           for each module
        4. Display each goal with: module, goal, this week's hours,
           and a simple progress bar

    Parameters:
        data (dict): The full study data dictionary.

    How to calculate "this week":
        - Get today's date: today = date.today()
        - Find the start of this week (Monday):
          week_start = today.toordinal() - today.weekday()
        - A session is this week if:
          date.fromisoformat(session["date"]).toordinal() >= week_start

    Progress bar example:
        "██████░░░░ 65%"
        - 10 characters total
        - Filled characters: percent // 10
        - Empty characters: 10 - (percent // 10)

    Hints:
        - Use min(percent, 100) so the bar never exceeds 100%
        - Use "█" for filled and "░" for empty
    """
    # YOUR CODE HERE
    pass


def calculate_streak(data):
    """
    Calculate and display the current study streak.

    A streak is the number of consecutive days that include
    at least one study session ending on today or yesterday.

    This function should:
        1. Print a section header
        2. Check if any sessions exist — if not, say so and return
        3. Get a sorted list of unique dates from all sessions
        4. Count consecutive days from the most recent date backwards
        5. Display the streak with an appropriate emoji:
           🟢 if studied today
           🟡 if studied yesterday (streak still alive)
           🔴 if streak is broken

    Parameters:
        data (dict): The full study data dictionary.

    Hints:
        - Use set() to remove duplicate dates
        - Use sorted(..., reverse=True) to sort newest first
        - Use date.fromisoformat() to convert string dates to date objects
        - Subtract two date objects to get a timedelta
        - Use .days on a timedelta to get the number of days difference
    """
    # YOUR CODE HERE
    pass


# =============================================================================
# MENU AND MAIN LOOP
# Complete these last — they connect everything together.
# =============================================================================

def show_menu():
    """
    Display the main menu and return the user's choice.

    The menu should show these options:
        1. Log a study session
        2. View progress by module
        3. View recent sessions
        4. Set a weekly goal
        5. View goal progress
        6. Check study streak
        0. Exit

    Returns:
        The user's input as a string (e.g. "1", "0")

    Hints:
        - Print a separator line before and after the options
        - Use input() to get the choice
        - Use .strip() to clean up the input
        - Return the raw string — let main() decide what to do with it
    """
    # YOUR CODE HERE
    pass


def main():
    """
    The main program loop.

    This function should:
        1. Load existing data using load_data()
        2. Print a welcome banner
        3. Enter a loop that:
           a. Shows the menu
           b. Reads the user's choice
           c. Calls the right function based on the choice
           d. Handles invalid choices gracefully
           e. Exits cleanly when the user chooses 0

    Hints:
        - Use while True: for the main loop
        - Use if/elif/else to handle each menu choice
        - Use break to exit the loop when choice is "0"
        - Print a friendly goodbye message before breaking
    """
    # YOUR CODE HERE
    pass


# =============================================================================
# This block runs main() when you execute the file directly.
# Do not change this.
# =============================================================================
if __name__ == "__main__":
    main()


# =============================================================================
# SELF-CHECK
#
# Before you consider this complete, test every scenario:
#
# [ ] Run the program — does the welcome banner appear?
# [ ] Choose option 1 — does it ask for module, duration, notes?
# [ ] Enter letters for duration — does it handle the error gracefully?
# [ ] Log three sessions on different modules
# [ ] Choose option 2 — do totals calculate correctly?
# [ ] Choose option 3 — do sessions appear newest first?
# [ ] Close the program and run it again
# [ ] Choose option 2 — is your data still there?
# [ ] Set a goal for one module
# [ ] Choose option 5 — does the progress bar appear correctly?
# [ ] Choose option 6 — does the streak calculate correctly?
# [ ] Choose option 0 — does the program exit cleanly?
# [ ] Enter an invalid option like "9" — does it handle it?
#
# If all boxes are ticked — you are done with Stage 1 and 2.
# Move on to Stage 3 in the tutorial.
# =============================================================================
