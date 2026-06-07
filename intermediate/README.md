# 🔵 Intermediate Challenge
## OU Study Tracker — Full Python Backend

**Level:** TM111 complete / TM112
**Time:** One week
**What you build:** A complete Python study tracker with data persistence, goals, and streak tracking

---

## Before You Start

Make sure you have:
- [ ] Completed TM111 or are comfortable writing Python functions
- [ ] Python installed — type `python3 --version` in your terminal
- [ ] VS Code installed
- [ ] Git installed and a GitHub account set up

If you have not done the Beginner Challenge — consider starting there first. It covers the concepts this challenge builds on.

---

## What You Are Building

A fully featured command line study tracker:

```
═════════════════════════════════════════════
   OU Study Tracker
   Track your learning. Hit your goals.
═════════════════════════════════════════════

── Menu ───────────────────────────────
  1. Log a study session
  2. View progress by module
  3. View recent sessions
  4. Set a weekly goal
  5. View goal progress
  6. Check study streak
  0. Exit
───────────────────────────────────────
```

With real data persistence — your sessions are saved to a file and loaded every time the program starts.

---

## How to Start

**Step 1 — Download the starter file**

Download `tracker_start.py` from this folder.

**Step 2 — Open it in VS Code and read it fully**

Before writing any code — read every function, every docstring, every comment. Understand what you are being asked to build before you start building.

**Step 3 — Start with data storage**

Complete `load_data()` and `save_data()` first. These are the foundation. Test them before moving to any other function.

**Step 4 — Work through the functions in order**

```
load_data()       → save_data()      → log_session()
show_progress()   → show_history()   → set_goal()
show_goals()      → calculate_streak() → show_menu()  → main()
```

---

## The Eight Functions

| Function | What It Does | Key Concepts |
|---|---|---|
| `load_data()` | Load JSON file or return empty structure | json, os.path, file reading |
| `save_data()` | Save data to JSON file | json.dump, file writing |
| `log_session()` | Collect and save a study session | input, dict, append, date |
| `show_progress()` | Total minutes grouped by module | loops, dict accumulation, formatting |
| `show_history()` | Last 10 sessions newest first | list slicing, reverse |
| `set_goal()` | Set weekly target hours per module | float, dict assignment |
| `show_goals()` | Progress bars for weekly goals | date arithmetic, string multiplication |
| `calculate_streak()` | Consecutive study days | set, sorted, date objects |
| `show_menu()` | Display menu and return choice | print, input |
| `main()` | Load data, loop, call functions | while, if/elif, break |

---

## Testing Your Work

After completing each function — test it immediately. Do not write all eight functions and then test. Test each one as you go.

Use the self-check list at the bottom of `tracker_start.py` to verify everything works correctly before considering it complete.

---

## Getting Stuck

1. **Read the docstring again** — it describes exactly what the function should do
2. **Print intermediate values** — see what your variables actually contain
3. **Test with simple data** — before testing the full program, test individual functions
4. **Google the concept** — not "how to build a study tracker" but "how does json.load work in Python"

Ask in the FTC Discord if stuck after trying — with task, expected behaviour, actual behaviour, and error message.

---

## When You Are Done

- [ ] All functions complete and tested
- [ ] Self-check list fully ticked
- [ ] Code committed to your GitHub fork with meaningful commit messages
- [ ] Share your finished tracker in the Discord

---

## How This Connects to the Full App

Your completed backend produces `study_data.json` — the data file that the Design & UX team's web frontend reads. When the team integrates, your Python code becomes the engine behind the web application.

Read the [Integration Guide](../docs/integration-guide.md) to understand how the pieces connect.

---

## Ready for More?

Try the [Design & UX Challenge](../design-ux/README.md) — a completely different skill set, equally important.

---

*Future Tech Collaborative — OU Computing & IT*
