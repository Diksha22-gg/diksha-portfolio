# Diksha Gopinathan, portfolio

Flask, SQLite, HTML, CSS and vanilla JavaScript.

## Run it
    python -m venv .venv
    .venv\Scripts\activate          # Windows
    source .venv/bin/activate       # Linux / macOS
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5000

## Where to edit
| What | File |
|---|---|
| All text, projects, skill levels | `content.py` |
| Colours and layout | `static/css/style.css` (colours are at the top) |
| Animations, demo, form | `static/js/main.js` |
| Server and security | `app.py`, `db.py` |

Yellow highlighted text is a placeholder. Fill it in, or run with `HIDE_PLACEHOLDERS=1`.

## Read contact messages
    python read_messages.py
Messages are stored in `instance/portfolio.db`. The site does not email you.

## Test
    pip install pytest
    pytest

## Before putting it online
- Set a long random `SECRET_KEY` and `COOKIE_SECURE=1`. Keep debug off.
- Use a production server (your host's WSGI setup), with `app:app`.
- Pick a host with a disk that persists, or messages are lost on restart.
- The 30 second limit is per browser session, so it only slows casual spam.
  Add an IP-based limit if you get abuse.
