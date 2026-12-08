# Godless Road

[![Backend CI](https://github.com/JackSnowdon/godless_road/actions/workflows/ci.yml/badge.svg)](https://github.com/JackSnowdon/godless_road/actions/workflows/ci.yml)

Godless Road is a post-apocalyptic fantasy strategy and tower-defence-inspired game built with Django, Django REST Framework, PostgreSQL, and React.

Players manage a caravan through a hostile world: balance supplies, carry capacity, survivors, and time while making imperfect decisions under pressure.

## Current focus

Development is currently focused on the core campaign loop:

- Create and continue campaigns
- View campaign state
- Advance time
- Manage caravan and camp resources
- Survive daily supply consumption

Act 0 is a short, curated tutorial campaign designed to introduce the core survival systems before the game opens into broader progression.

## Tech stack

- **Backend:** Django, Django REST Framework
- **Database:** PostgreSQL
- **Frontend:** React
- **Testing:** pytest, pytest-django
- **CI:** GitHub Actions

## Getting started

### Backend

1. Create and activate a Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file using `.env.example` as a template.
4. Apply migrations:

```bash
python manage.py migrate
```

5. Start the development server:

```bash
python manage.py runserver
```

### Tests

Run the full backend test suite:

```bash
pytest
```

Run Django system checks:

```bash
python manage.py check
```

## API

The backend exposes an authenticated JSON API for campaign management.

Current campaign endpoints:

```text
GET  /api/campaigns/
GET  /api/campaigns/<id>/state/
POST /api/campaigns/<id>/advance-time/
```

Campaigns are owner-scoped: users can only access their own campaigns. Further endpoint and design documentation will be added in the `docs/` folder.

## Project principles

- Small, focused feature increments
- Tests alongside API development
- Secure, owner-scoped endpoints by default
- Clear separation between API, services, and domain models
- A tightly interlocking survival-focused gameplay loop

## Documentation

Detailed design decisions, gameplay systems, and API contracts will live in the `docs/` folder.