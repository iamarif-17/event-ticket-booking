# Event Ticket Booking System

Full-stack TDD kata: FastAPI + PostgreSQL backend, React + Tailwind frontend.

Work in progress.

## Backend: run the tests

```bash
docker compose up -d
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest
```

On Windows, activate with `.venv\Scripts\activate`.
