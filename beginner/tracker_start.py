# =============================================================================
# OU Study Tracker — Beginner Challenge
# Future Tech Collaborative / OU Computing & IT
# =============================================================================
#
# Welcome to your first Python project.
#
# You are going to build a study tracker that:
#   - Asks you what module you studied
#   - Asks how long you studied
#   - Remembers your sessions
#   - Shows you your study history
#
# There are THREE tasks to complete.
# Read each one carefully before writing any code.
# Work through them in order — each one builds on the last.
#
# Run your file at any point with:
#   python3 tracker_start.py
#
# =============================================================================


# This list will store all your study sessions.
# Each session will be a dictionary with "module" and "duration" keys.
# You do not need to change this line.
sessions = []


# =============================================================================
# TASK 1 — Log a session
#
# Complete the function below so that it:
#   1. Asks the user: "What module did you study? "
#   2. Asks the user: "How many minutes did you study? "
#   3. Creates a dictionary with the two answers
#   4. Adds the dictionary to the sessions list
#   5. Prints a confirmation message
#
# A dictionary looks like this:
#   session = {
#       "module": "TM111",
#       "duration": 60
#   }
#
# To add something to a list use:
#   sessions.append(session)
#
# To get input from the user use:
#   answer = input("Your question here: ")
#
# Hint: duration should be stored as a number, not text.
#       Use int() to convert it: int("60") gives you 60
# =============================================================================

def log_session():
    # YOUR CODE HERE
    pass


# =============================================================================
# TASK 2 — Show all sessions
#
# Complete the function below so that it:
#   1. Checks if there are any sessions — if not, print a message and return
#   2. Loops through every session in the sessions list
#   3. Prints the module and duration for each one
#
# To check if a list is empty:
#   if len(sessions) == 0:
#       print("No sessions yet.")
#       return
#
# To loop through a list:
#   for session in sessions:
#       print(session["module"])
#
# Example output:
#   TM111 — 60 minutes
#   TM254 — 45 minutes
# =============================================================================

def show_sessions():
    # YOUR CODE HERE
    pass


# =============================================================================
# TASK 3 — Make the menu work
#
# The menu loop below is already written and running.
# Your job is to fill in the if/elif/else block so that:
#   - Typing 1 calls log_session()
#   - Typing 2 calls show_sessions()
#   - Typing 0 prints "Goodbye!" and stops the program
#   - Anything else prints "Please choose 0, 1 or 2"
#
# To stop a while loop use: break
#
# Hint: choice is a string, so compare it with "1" not 1
# =============================================================================

print("=" * 40)
print("   OU Study Tracker")
print("=" * 40)

while True:
    print("\n1. Log a study session")
    print("2. Show my sessions")
    print("0. Exit")
    choice = input("\nChoose an option: ").strip()

    # YOUR CODE HERE


# =============================================================================
# WELL DONE — if everything is working, try these extension challenges:
#
# EXTENSION 1
#   Show the total minutes studied across all sessions at the bottom
#   of show_sessions(). Hint: use a variable that starts at 0 and
#   adds each session's duration inside the loop.
#
# EXTENSION 2
#   What happens if the user types letters instead of a number for
#   the duration? Fix the program so it does not crash.
#   Hint: look up "try except" in Python.
#
# EXTENSION 3
#   Add a third option to the menu: "Show total by module"
#   This should show how many minutes you have studied per module.
#   TM111: 105 minutes
#   TM254: 60 minutes
#
# When you are done — share your code in the FTC Discord!
# =============================================================================
