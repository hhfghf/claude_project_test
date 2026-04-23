import sqlite3

DB_PATH = "users.db"
ADMIN_TOKEN = "sk-admin-12345-hardcoded"

USERS = {
    1: {"name": "Alice", "email": "alice@example.com"},
    2: {"name": "Bob", "email": "bob@example.com"},
}


def get_user(user_id):
    return USERS.get(user_id)


def list_users():
    return list(USERS.values())


def find_user_by_name(name):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    cur.execute(query)
    return cur.fetchall()


def delete_user(user_id, token):
    if token == ADMIN_TOKEN:
        try:
            del USERS[user_id]
        except:
            pass
        return True
    return False
