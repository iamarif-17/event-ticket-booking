# Box Office: Event Ticket Booking System

A full-stack TDD kata. Users search and book events; admins manage them.

- **Backend:** FastAPI, SQLAlchemy, PostgreSQL, JWT, pytest
- **Frontend:** React (Vite), Tailwind CSS, Vitest
- **CI:** GitHub Actions

## Run it locally

Needs Python 3.12+, Node 22+ and Docker (or your own PostgreSQL).

```bash
docker compose up -d          # PostgreSQL with the dev and test databases
```

Backend:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # then set JWT_SECRET (32+ characters)
python -m app.seed_admin you@example.com
uvicorn app.main:app --reload # API docs: http://localhost:8000/docs
```

Frontend, in a second terminal:

```bash
cd frontend
npm ci
npm run dev                   # http://localhost:5173
```

## Tests

```bash
cd backend && pytest --cov=app
cd frontend && npm test
```

Results: [docs/test-report](docs/test-report/README.md).

## Design

`routers -> services -> repositories`. Business rules live in services, which depend on
storage protocols (`services/ports.py`). Domain errors become HTTP codes in one place.

| Decision | Reason / trade-off |
|---|---|
| Row locks on booking, cancelling and adding seats | No overselling or lost updates |
| `PUT` cannot change seats | An edit can't overwrite live bookings; capacity can't be reduced |
| Events with bookings can't be deleted | Keeps booking history |
| Started events can't be edited | History stays accurate |
| Injected clock | Time-based rules are testable |
| `create_all`, no migrations | Fine for a kata, not for production |
| 1-hour JWT in `localStorage` | Simple; no refresh or revocation, exposed to XSS |

## API

| Method and path | Access |
|---|---|
| `POST /api/auth/register`, `POST /api/auth/login` | Public |
| `GET /api/auth/me` | User (added for the UI) |
| `GET /api/events`, `GET /api/events/search` | User |
| `POST /api/events`, `PUT`/`DELETE /api/events/{id}` | Admin |
| `POST /api/events/{id}/add-seats` | Admin |
| `POST /api/events/{id}/book` | User |
| `GET /api/bookings/me`, `POST /api/bookings/{id}/cancel` | User |

## Screenshots

| Events | Booking |
|---|---|
| ![Events](docs/screenshots/events.png) | ![Booking](docs/screenshots/booking-modal.png) |

| My bookings | Admin |
|---|---|
| ![My bookings](docs/screenshots/my-bookings.png) | ![Admin](docs/screenshots/admin.png) |

| Login | Mobile |
|---|---|
| ![Login](docs/screenshots/login.png) | ![Mobile](docs/screenshots/mobile.png) |

## My AI Usage

**Tool:** Claude (Anthropic), in the Claude chat app. The build chat is in [`prompts/`](prompts/).
A second chat, used for local setup, debugging and submission help, is not included.

**My part**
- The frontend design is mine: colour palette, fonts, pages, ticket-style event cards,
  sold-out and started states, and the booking modal with stepper and live total.
- I chose the tech stack (FastAPI, PostgreSQL, SQLAlchemy, pytest, JWT, React with Vite,
  Tailwind CSS, GitHub Actions) and set the working rules: test-first, separate commits,
  layered design.
- Claude proposed the repository structure, test list and open questions; I made the calls.
- I ran the tests and the app on my machine, fixed the local setup and pushed to GitHub.

**Claude's part**
- Claude wrote the tests, the production code and the commits, built the UI to my design,
  ran the tests in its own sandbox and took the screenshots with a scripted browser run.
  AI commits carry a co-author trailer.

**Where the TDD was not pure**
- A few tests are guards that passed on arrival (for example, the last-seat concurrency test).
- UI logic, the event card and the booking modal were test-driven; the pages were not.

**Reflection**

Setting the project up on my Mac taught me the most:

- All 87 tests first failed because a local PostgreSQL was taking port 5432
  instead of the Docker database.
- The backend would not start until I set a JWT_SECRET.
- Creating an event failed when Docker had stopped. The server log and
  `docker compose ps` showed the cause.

I learned to read the actual error before changing anything. Next time I
would check for port conflicts first, push early so CI runs sooner, and
build in smaller stages so I can review each one properly.

Claude helped me draft this reflection.