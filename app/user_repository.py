from app.db import get_connection


def get_user(user_id: int):
    conn = get_connection()
    return conn.execute(
        "SELECT id, name, email FROM users WHERE id = ?", (user_id,)
    ).fetchone()

def search_users(name: str):
    conn = get_connection()
    query = f"SELECT id, name, email FROM users WHERE name LIKE '%{name}%'"
    return conn.execute(query).fetchall()