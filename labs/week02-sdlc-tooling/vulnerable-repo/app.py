"""Week 2 lab sample with the Task 8 fixes applied."""
import os
import sqlite3
import subprocess

from argon2 import PasswordHasher
from flask import Flask, request

app = Flask(__name__)
password_hasher = PasswordHasher()

AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
DB_PASSWORD = os.getenv("DB_PASSWORD")


@app.route("/user")
def user():
    name = request.args.get("name", "")
    con = sqlite3.connect("app.db")
    q = "SELECT * FROM users WHERE name = ?"
    return str(con.execute(q, (name,)).fetchall())


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    if not host or host.startswith("-"):
        return "Invalid host", 400
    return subprocess.check_output(["ping", "-c", "1", host], shell=False)


def store_password(pw):
    return password_hasher.hash(pw)


if __name__ == "__main__":
    app.run(debug=False)