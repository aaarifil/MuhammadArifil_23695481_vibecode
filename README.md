# Vibe Coding - Student Management

Personal: [Muhammad Arifil - 23695481]

Tech stack: FastAPI, React Js, SQLite

Tools: Lovable, Angrivity, Cursor, Windsurf…

Log:

- Part 1 (MVP): created a FastAPI backend (part1/backend) and a React CDN frontend (part1/frontend/index.html). Backend endpoints: list/add/edit/delete students. SQLite DB: `part1_backend.db`. Sample data: `part1/backend/sample_data.py`.

- Part 2 (Extended): added `Class` table, student-class relation, search, statistics, and CSV export. Updated backend in `part2/backend` and frontend in `part2/frontend/index.html`. DB file: `part2_backend.db`.

Run instructions

Prerequisites (one-time):

- Python 3.10+ recommended.
- (Optional) create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Part 1 (MVP)

1. Install dependencies:

```powershell
python -m pip install -r "part1\backend\requirements.txt"
```

2. Seed sample data (creates `part1_backend.db`):

```powershell
python part1\backend\sample_data.py
```

3. Start backend API (runs on port 8000):

```powershell
uvicorn part1.backend.main:app --reload --port 8000
```

4. Serve frontend (separate static server) and open in browser:

```powershell
cd part1\frontend
python -m http.server 5500
```

Open: http://127.0.0.1:5500

Notes:
- The API root (`http://127.0.0.1:8000`) will return 404 because the app exposes API routes (e.g. `/students`) but no root page. Use `/students` or `/docs` for API access.
- To test the API directly:

```powershell
curl http://127.0.0.1:8000/students
```

Part 2 (Extended)

1. Install dependencies:

```powershell
python -m pip install -r "part2\backend\requirements.txt"
```

2. Seed sample data (creates `part2_backend.db`):

```powershell
python part2\backend\sample_data.py
```

3. Start backend API (port 8000):

```powershell
uvicorn part2.backend.main:app --reload --port 8000
```

4. Serve frontend and open in browser:

```powershell
cd part2\frontend
python -m http.server 5501
```

Open: http://127.0.0.1:5501

API quick checks:

```powershell
curl http://127.0.0.1:8000/students
curl http://127.0.0.1:8000/classes
curl http://127.0.0.1:8000/stats
curl -OJ http://127.0.0.1:8000/students/export
```

Optional: serve frontend from the backend (single origin)

If you prefer a single URL (no separate static server), you can mount the frontend in the FastAPI app. Example (add to `part2/backend/main.py` or `part1/backend/main.py`):

```py
from fastapi.staticfiles import StaticFiles
app.mount('/', StaticFiles(directory='../frontend', html=True), name='frontend')
```

This will make `http://127.0.0.1:8000` serve the `index.html` SPA while keeping API routes available.

Data: sample seeders are in each backend folder.

Submission: push this workspace to GitHub. Keep two versions by preserving `part1/` and `part2/` directories.
