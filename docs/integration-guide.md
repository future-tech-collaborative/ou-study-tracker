# Integration Guide
## Bringing the Three Challenges Together

**Prerequisite:** All three challenges complete
**Time:** Two to three weeks as a team
**Outcome:** A deployed, full-stack web application built by the whole community

---

## What Integration Means

Each challenge produced one piece of a real application:

```
Beginner team
└── Understands the data model and user needs
    Deep familiarity with what the app does
    Natural fit for: testing, documentation, user research

Intermediate team
└── Built tracker_start.py → complete Python backend
    Produces study_data.json with real session data
    Natural fit for: backend development, API, data layer

Design & UX team
└── Built index.html → polished web frontend
    Reads and displays study data beautifully
    Natural fit for: frontend, deployment, accessibility
```

Integration is the phase where these three pieces become one working application — and where the team works together properly for the first time.

---

## Phase 1 — Connect the Frontend to the Backend Data

**Duration:** Week 1
**Lead:** Intermediate team
**Support:** Design & UX team

The web frontend currently uses hardcoded sample data. The Python backend saves real data to `study_data.json`. This phase connects them.

### Step 1.1 — Run a local server

The browser cannot load local JSON files directly due to security restrictions. You need a simple local server:

```bash
# Navigate to your project folder
cd ou-study-tracker

# Start a local server
python3 -m http.server 8000

# Open in browser
# http://localhost:8000/design-ux/index.html
```

### Step 1.2 — Update the frontend to load real data

Replace the hardcoded session arrays in `index.html` with a fetch call:

```javascript
// Replace this:
const sessions = [
    { module: "TM254", notes: "SQL basics", duration: 60, date: "Today" },
    // ...
];

// With this:
let sessions = [];
let goals = {};

fetch("../study_data.json")
    .then(response => response.json())
    .then(data => {
        sessions = data.sessions || [];
        goals = data.goals || {};
        renderSessions();
        renderProgress();
        renderGoals();
    })
    .catch(() => {
        // Show empty state if no data file exists yet
        renderEmptyState();
    });
```

### Step 1.3 — Match the data structure

The Python backend saves data in this structure:

```json
{
    "sessions": [
        {
            "date": "2026-05-15",
            "module": "TM111",
            "duration_minutes": 90,
            "notes": "Variables and loops"
        }
    ],
    "goals": {
        "TM111": 5.0,
        "TM254": 4.0
    }
}
```

Make sure the frontend reads `duration_minutes` — not `duration`. Update any field names that do not match.

### Step 1.4 — Test end to end

1. Run `tracker_start.py` and log three sessions
2. Open the web frontend via the local server
3. Verify your sessions appear in the dashboard
4. Log another session in Python
5. Refresh the browser — the new session should appear

---

## Phase 2 — Build a Simple API

**Duration:** Week 2
**Lead:** Intermediate team
**Support:** All teams

Currently the web frontend can only read data — it cannot save new sessions. To save from the web interface, you need a backend API.

### Step 2.1 — Install Flask

```bash
pip3 install flask
```

### Step 2.2 — Create the API server

Create a new file called `server.py`:

```python
from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os
from datetime import date

app = Flask(__name__)
CORS(app)   # Allows the browser to talk to this server

DATA_FILE = "study_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"sessions": [], "goals": {}}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

# GET /sessions — return all sessions
@app.route("/sessions", methods=["GET"])
def get_sessions():
    data = load_data()
    return jsonify(data)

# POST /sessions — add a new session
@app.route("/sessions", methods=["POST"])
def add_session():
    data = load_data()
    session = request.json
    session["date"] = str(date.today())
    data["sessions"].append(session)
    save_data(data)
    return jsonify({"status": "ok", "session": session})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
```

### Step 2.3 — Run the server

```bash
python3 server.py
```

The API is now running at `http://localhost:5000`

### Step 2.4 — Update the frontend to use the API

Replace the fetch call in `index.html`:

```javascript
// Load sessions from the API
fetch("http://localhost:5000/sessions")
    .then(res => res.json())
    .then(data => {
        sessions = data.sessions || [];
        goals = data.goals || {};
        renderAll();
    });

// Save a new session via the API
function logSession() {
    const session = {
        module: document.getElementById("modal-module").value,
        duration_minutes: parseInt(document.getElementById("modal-duration").value),
        notes: document.getElementById("modal-notes").value || ""
    };

    fetch("http://localhost:5000/sessions", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(session)
    })
    .then(res => res.json())
    .then(() => {
        sessions.unshift({ ...session, date: "Just now" });
        renderAll();
        closeModal();
        showToast("Session saved");
    });
}
```

---

## Phase 3 — Deploy

**Duration:** Week 3
**Lead:** Design & UX team
**Support:** All teams

A live URL means everyone can use it and every contributor has something real to show.

### Option A — Deploy the frontend only (simplest)

If you want to deploy the static frontend without a backend API:

**Netlify — free, takes 2 minutes:**
1. Go to netlify.com
2. Drag the `design-ux/` folder onto the page
3. Get a live URL instantly

**GitHub Pages — free, uses your existing repo:**
1. Go to your repository settings
2. Pages → Source → Deploy from branch
3. Select `main` branch and `/design-ux` folder
4. Your site is live at `username.github.io/ou-study-tracker`

### Option B — Deploy the full stack (intermediate)

**Railway — free tier, deploys Flask apps:**
1. Go to railway.app
2. Connect your GitHub repository
3. Railway detects Flask and deploys automatically
4. Set the start command: `python3 server.py`

---

## Roles During Integration

| Role | Beginner Team | Intermediate Team | Design & UX Team |
|---|---|---|---|
| Phase 1 | Write and run test cases | Update data loading in frontend | Fix field name mismatches |
| Phase 2 | Test every API endpoint | Build and test the Flask API | Update frontend to use API |
| Phase 3 | Write the deployment README | Help debug server issues | Lead the deployment |

---

## Testing Checklist

Before considering integration complete:

```
Data layer:
├── [ ] Sessions saved by Python appear in the web frontend
├── [ ] Sessions logged via web form are saved to the JSON file
├── [ ] Goals set in Python appear in the web frontend
└── [ ] Data persists after closing and reopening everything

Frontend:
├── [ ] Empty state displays correctly when no data exists
├── [ ] Progress bars calculate correctly from real data
├── [ ] Session list shows newest first
├── [ ] Weekly goal progress reflects real sessions
└── [ ] Mobile layout works correctly

API:
├── [ ] GET /sessions returns all sessions
├── [ ] POST /sessions saves a new session
├── [ ] Invalid data is handled gracefully
└── [ ] Server errors do not crash the frontend

Deployment:
├── [ ] Live URL is accessible from any device
├── [ ] All team members can access it
└── [ ] README updated with the live URL
```

---

## Every Contributor Gets

```
├── A GitHub repository with real commits
│   showing your specific contribution
│
├── A live deployed application to show
│   with a real URL
│
├── Experience working in a real team
│   with real integration challenges
│
└── A project to reference in interviews:
    "I built the [backend / frontend / UX layer]
     of a collaborative study tracker application.
     The team integrated three separate contributions
     into a single deployed web application."
```

---

## After Integration

The project does not stop here. Future ideas:

```
Short term:
├── User authentication — multiple people can use it
├── Module deadline tracking
└── Weekly email summary

Medium term:
├── Mobile app version
├── Integration with OU module calendar
└── Study group features — compare progress with friends

Long term:
└── This project becomes a Future Tech Collaborative
    flagship — maintained and improved by new members
    every semester
```

---

*Future Tech Collaborative — OU Computing & IT*
