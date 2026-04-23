import os
import sys
import hashlib
import sqlite3
import json

API_KEY = "sk-live-abcdef0123456789-SHOULD-NOT-BE-HERE"
DB_PATH = "users.db"


def HashPassword(pwd):
    return hashlib.md5(pwd.encode()).hexdigest()


def login(username, password):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    q = "SELECT * FROM users WHERE name = '" + username + "' AND pwd = '" + HashPassword(password) + "'"
    cur.execute(q)
    row = cur.fetchone()
    if row:
        return True
    return False


def read_user_file(filename):
    path = "/var/app/userdata/" + filename
    f = open(path)
    data = f.read()
    return data


def save_token(user_id, token):
    try:
        f = open("tokens.json", "w")
        f.write(json.dumps({"user": user_id, "token": token, "api_key": API_KEY}))
    except:
        pass


def very_long_line_doing_many_things(a, b, c, d, e):
    return (a + b) * c - d / e if e != 0 else (a + b) * c - d  # noqa - intentionally long and confusing line used for review demo purposes only, do not merge
