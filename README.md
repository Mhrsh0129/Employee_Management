# Employee Management

Desktop GUI app (Tkinter + MySQL) for adding, listing, promoting, and removing employees. The app auto-creates the MySQL database and table if they do not exist.

## Requirements
- Python 3.10+
- MySQL server

## Setup
1) Create and activate a virtual environment
- Windows: `python -m venv .venv` then `.venv\Scripts\activate`
- macOS/Linux: `python -m venv .venv` then `source .venv/bin/activate`

2) Install dependencies
- `pip install -r requirements.txt`

3) Configure environment
- Copy `.env.example` to `.env`
- Update values with your MySQL credentials

4) Run
- Ensure MySQL is running and accessible
- `python main.py`

The app will create the `employee_management` database (or the name you set in `.env`) and the `employees` table on first run.

## Environment variables
- `DB_HOST` (default: localhost)
- `DB_USER` (default: root)
- `DB_PASSWORD`
- `DB_NAME` (default: employee_management)

## GitHub publishing
- Initialize: `git init -b main`
- Stage: `git add .`
- Commit: `git commit -m "Initial commit"`
- Create a new repo named `Employee_management` on GitHub (public)
- Add remote: `git remote add origin https://github.com/<your-username>/Employee_management.git`
- Push: `git push -u origin main`

## Notes
- Secrets are loaded from `.env` and `.env` is ignored by git.
- The GUI runs locally; ensure network access to MySQL if the DB is remote.
