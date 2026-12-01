"""
Tiny sample web app for Week 1 threat modeling.
You will NOT exploit this in Week 1 — you will draw a data-flow diagram
and apply STRIDE to its components (web client, app, SQLite DB, /upload).
"""
from flask import Flask, request, jsonify, send_from_directory, abort
from werkzeug.utils import secure_filename
import sqlite3, os
from uuid import uuid4

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024
DB = "notes.db"
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def init_db():
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, owner TEXT, body TEXT)")
    con.commit(); con.close()

@app.route("/notes", methods=["GET", "POST"])
def notes():
    con = sqlite3.connect(DB)
    if request.method == "POST":
        owner = request.json.get("owner", "anon")
        body = request.json.get("body", "")
        con.execute("INSERT INTO notes (owner, body) VALUES (?, ?)", (owner, body))
        con.commit()
    rows = con.execute("SELECT id, owner, body FROM notes").fetchall()
    con.close()
    return jsonify(rows)

@app.route("/upload", methods=["POST"])
def upload():
    f = request.files.get("file")
    if f is None or not f.filename:
        abort(400, "A file with a filename is required")
    original_name = f.filename
    if ("/" in original_name or "\\" in original_name
            or secure_filename(original_name) != original_name):
        abort(400, "Use a plain safe filename without path components")
    if not original_name.lower().endswith(".txt"):
        abort(415, "Only .txt files are accepted")
    stored_name = uuid4().hex + ".txt"
    destination_path = os.path.join(UPLOAD_DIR, stored_name)
    destination = open(destination_path, "xb")
    try:
        with destination:
            f.save(destination)
    except Exception:
        os.unlink(destination_path)
        raise
    return {"saved": stored_name}

@app.route("/files/<name>")
def files(name):
    return send_from_directory(UPLOAD_DIR, name)

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
