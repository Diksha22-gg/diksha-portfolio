"""Print contact form messages. Run: python read_messages.py"""
from app import app
from db import get_db


def clean(text):
    """Strip control characters so a message can't tamper with your terminal."""
    return "".join(ch for ch in text if ch.isprintable() or ch == "\n")


with app.app_context():
    rows = get_db().execute("SELECT * FROM messages ORDER BY id DESC").fetchall()
    if not rows:
        print("No messages yet.")
    for row in rows:
        print(f"\n#{row['id']}  {row['created_at']} UTC\n"
              f"{clean(row['name'])} <{clean(row['email'])}>\n{clean(row['message'])}")
