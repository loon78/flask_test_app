# Minimal Flask app

This is a tiny scaffolded Flask app. Files added:

- `app.py` — Flask application entrypoint
- `templates/index.html` — simple homepage template
- `requirements.txt` — lists Flask dependency

Quick start (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
# Option 1: run with flask CLI
$env:FLASK_APP = 'app.py'
flask --app app run
# Option 2: run directly (development only)
python app.py
```

Notes:
- This is intentionally minimal. For production, run under a WSGI server (gunicorn/uvicorn) and disable debug mode.
- If you want a full-featured starter (authentication, database, blueprints, testing, CI), I can scaffold that or use a template generator like Cookiecutter.
