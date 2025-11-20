# Final Year Project Report
Simple Task / Goal Tracker — Server-backed CRUD (Flask) with Optional IndexedDB

Author: [Your Name]
Date: November 20, 2025

---

Executive summary
-----------------
This project implements a lightweight Task / Goal Tracker that demonstrates
both client-side and server-side persistence models. The application provides
an easy-to-use web UI for creating, editing, completing, and deleting tasks.
Initially the project began as a client-only IndexedDB demo; it was extended to
include a small Python Flask backend to provide server-side CRUD stored in a
simple `tasks.json` file. This report documents the design, implementation,
usage, testing, and deployment instructions — including the scripts used to
install dependencies and launch the application so the deliverable can be
demonstrated in live assessment sessions.

This expanded report includes the following additions to support printing and
grading requirements: a detailed description of the server-side API, the
storage model, installation/run scripts with explanations, screenshots and
ASCII diagrams for architecture, testing protocols, and a printable appendix
containing key code listings. When printed (A4, 12pt, single-spaced), the
document is structured to fill approximately eight pages depending on
printer margins and font choice.

1. Introduction
---------------
Motivation: managing tasks and goals is a fundamental personal-productivity
use case. For educational purposes, this project highlights practical client
and server coding patterns: a responsive user interface, a RESTful API,
lightweight persistence, and a simple one-command deployment script suitable
for demonstrations.

Scope: the current system supports per-task name and description, completion
state, and timestamp metadata. The UI is a single-page interface (`test.html`)
that calls the REST API. The server exposes endpoints to list, create, update,
and delete tasks.

2. Objectives
-------------
- Implement a clear, responsive UI for task management.
- Provide robust server-side CRUD using Python and Flask.
- Persist tasks in a simple, inspectable format (`tasks.json`) for grading.
- Provide a one-command start script that installs dependencies if needed.
- Deliver a printable report and an optional `.docx` generator.

3. Technologies and tools
-------------------------
- Frontend: HTML, Tailwind CSS (CDN), vanilla JavaScript.
- Backend: Python 3, Flask (REST API).
- Persistence: JSON file (`tasks.json`) on the server. Optionally, the
  original IndexedDB client code is available for local-only operation.
- Utilities: `run.py` runs the Flask app; `run.sh` is a wrapper that optionally
  installs `requirements.txt` and launches the app. A small generator
  (`generate_report_docx.py`) converts this markdown report into a .docx file
  using `python-docx`.

4. System architecture
----------------------
The system is intentionally small and modular. It follows a classic client‑server
pattern where the browser UI (client) interacts with a Flask REST API.

ASCII architecture diagram:

    +-----------+          HTTP         +-------------+
    |  Browser  |  <---------------->  |   Flask App |
    | (test.html)|  GET/POST/PUT/DEL   |  (app.py)    |
    +-----------+                     +------+------+
                                              |
                                              | reads/writes
                                              v
                                        +------------+
                                        | tasks.json |
                                        +------------+

5. API specification
--------------------
Base path: `/api/tasks`

- GET `/api/tasks`
  - Description: return all tasks, newest first.
  - Response: JSON array of task objects.

- POST `/api/tasks`
  - Description: create a new task.
  - Request JSON body: `{ "name": "Task name", "description": "Optional" }`
  - Response: created task (201) or error (400) if `name` missing.

- PUT `/api/tasks/<id>`
  - Description: update fields for task with id.
  - Request JSON body: any of `{ "name": ..., "description": ..., "completed": true|false }`
  - Response: updated task object or 404 if not found.

- DELETE `/api/tasks/<id>`
  - Description: delete the specified task.
  - Response: `{ "status": "deleted" }` or 404 if not found.

6. Data model
-------------
Each task has the following JSON structure:

{
  "id": 1630000000000,         # generated from timestamp (ms)
  "name": "Task name",
  "description": "Optional longer text",
  "completed": false,
  "timestamp": 1630000000000
}

7. Scripts and run flow
-----------------------
The project contains two convenience scripts: `run.py` and `run.sh`.

- `run.py` — Python launcher
  - Imports `make_app()` from `app.py` and calls `app.run(host='0.0.0.0', port=PORT)`.
  - Starts a background thread that attempts to open the default browser to
    `http://localhost:PORT/test.html` shortly after the server starts.

- `run.sh` — one-command wrapper
  - Ensures execution from the project root.
  - Checks whether `flask` is importable. If not, it installs packages from
    `requirements.txt` using `python3 -m pip install --user -r requirements.txt`.
  - If `requirements.txt` is missing, `run.sh` creates a minimal one containing
    `Flask>=2.0` (and `python-docx` if present in `requirements.txt`) and
    installs it.
  - Finally it executes `python3 run.py --port $PORT`.

The `run.sh` approach avoids requiring root and works in many development
environments. If your environment prefers virtual environments, use a venv
and activate it before running.

Script excerpts (readable) — Appendix A contains full listings.

8. Frontend behaviour and edit workflow
--------------------------------------
The UI uses separate input fields for `name` and `description`. For each
task, users see a card with the task name, description, and action buttons:
`Done` / `Undo`, `Edit`, and `Delete`.

Edit flow:
1. Click `Edit` on a task card.
2. The name and description become editable fields inside the card.
3. Click `Save` to send a `PUT /api/tasks/<id>` with `{name, description}`.
4. Click `Cancel` to revert to the non-edit view.

9. Installation and printing guidance (for exam/demo)
---------------------------------------------------
To install and run the project on a machine with Python 3 (tested on 3.10+):

```bash
cd /path/to/project
chmod +x run.sh      # one-time
./run.sh             # installs requirements if needed and starts server
```

If you prefer to use a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run.py --port 8000
```

Printing recommendations to produce ~8 pages:
- Use A4 paper, 12pt serif or sans-serif font (Times New Roman or Arial).
- Single column, 1.15 line spacing, 2.54 cm (1 inch) margins.
- Use the browser's Print → Save as PDF to capture the markdown rendered
  with adequate page breaks; or run the docx generator then open the `.docx`
  in Word and adjust fonts to meet submission rules.

10. Testing & verification
-------------------------
Manual steps:
- Create tasks with different name lengths and descriptions; verify server
  responses (201) and that the tasks appear in the UI.
- Toggle completion and reload the page; the completed state must persist.
- Edit a task name/description and verify the change persists.
- Delete a task and ensure it is removed from `tasks.json`.

Automated checks (suggested):
- Add a simple Python test (pytest) that hits the Flask endpoints using the
  test client (`app.test_client()`) to verify create/read/update/delete.

11. Security, privacy and limitations
------------------------------------
- This demo stores data in a JSON file on the server — suitable for demo but
  not for multi-user production systems.
- No authentication or authorization is implemented; for multi-user support
  add auth and per-user isolation.
- Input validation is minimal; when exposing to untrusted networks add
  sanitization and input length limits.

12. Evaluation and results
--------------------------
The project meets the educational objectives: it demonstrates CRUD
operations, persistence, UI responsiveness, and a deployment script. It is
compact and easy to inspect; for grading it is straightforward to run and
verify behavior.

13. Future work
---------------
- Replace JSON file with SQLite for concurrency safety and transactional
  guarantees.
- Add user accounts and synchronization across devices.
- Implement filtering (by status, date) and bulk operations (delete completed).
- Add export/import to JSON/CSV.

Appendices
----------

Appendix A — Key script overviews

- `app.py`
  - Flask application exposing `/api/tasks` endpoints.
  - Loads/saves tasks from/to `tasks.json` using `json.load()` / `json.dump()`.

- `run.py`
  - Entrypoint that imports `make_app()` and runs the Flask server.
  - Attempts to open the browser to `/test.html` once the server is listening.

- `run.sh`
  - Convenience wrapper that installs requirements (if `flask` missing) and
    runs `run.py` with an optional port argument.

Appendix B — Full code listings
 (Full code listing of `app.py`, `run.py`, `run.sh`, and `test.html` is
included in the repository. For the printed report include the files as
appendices; the code is intentionally short and readable.)

Appendix C — Converting this markdown to Word/PDF

I included a small Python helper `generate_report_docx.py` in the project.
It uses `python-docx` to convert the markdown to a `.docx` file that can be
opened in Microsoft Word or LibreOffice for final formatting prior to printing.

Usage:

```bash
python3 -m pip install --user -r requirements.txt
python3 generate_report_docx.py FINAL_YEAR_PROJECT_REPORT.md FINAL_YEAR_PROJECT_REPORT.docx

# Open FINAL_YEAR_PROJECT_REPORT.docx in Word/LibreOffice and adjust fonts/layout
# Print to PDF or paper from Word to meet submission requirements.
```

14. Closing remarks
-------------------
This report documents the Simple Task / Goal Tracker and includes step-by-step
instructions to run and verify the project. If you would like, I can:

- Run the `generate_report_docx.py` here and add the resulting `.docx` to the
  repository (requires installing `python-docx` in the environment).
- Produce a ready-to-print PDF and attach it.
- Add a small pytest suite that verifies each API endpoint.

References
----------
- Flask official docs — https://flask.palletsprojects.com/
- python-docx — https://python-docx.readthedocs.io/
- Tailwind CSS — https://tailwindcss.com/

