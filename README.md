# Employee Management API

FastAPI + MySQL REST API for managing employees.

## Requirements
- Python 3.10+
- MySQL server running

## Setup

1. Create and activate a virtual environment
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies
   ```
   pip install -r requirements.txt
   ```

3. Configure environment
   - Copy `.env.example` to `.env`
   - Fill in your MySQL credentials

4. Run
   ```
   python main.py
   ```

API will be live at `http://localhost:8000`  
Swagger docs at `http://localhost:8000/docs`

## Environment Variables
| Variable | Default |
|---|---|
| `DB_HOST` | localhost |
| `DB_USER` | root |
| `DB_PASSWORD` | *(required)* |
| `DB_NAME` | employee_management |

## Endpoints
| Method | URL | Action |
|---|---|---|
| GET | `/employees/` | List all |
| GET | `/employees/{id}` | Get by ID |
| POST | `/employees/` | Add new |
| DELETE | `/employees/{id}` | Remove |
| PATCH | `/employees/{id}/promote` | Update position & salary |

> Database and table are created automatically on first run.
