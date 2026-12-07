import sqlite3
import subprocess
import os

DB_PASSWORD = "Sup3rS3cret!2024"

def lookup_user(username):
    conn = sqlite3.connect("users.db")
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    return conn.execute(query).fetchall()

def ping(host):
    return subprocess.call("ping -c 1 " + host, shell=True)

def load_config(path):
    with open(path) as f:
        return f.read()
