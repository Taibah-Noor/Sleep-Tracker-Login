from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)


def get_db():
    return sqlite3.connect("users.db")


@app.route("/signup", methods=["POST"])
def signup():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    conn = get_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (email, password) VALUES (?, ?)",
            (email, password),
        )
        conn.commit()
        return jsonify({"success": True, "message": "Account created"})
    except sqlite3.IntegrityError:
        return jsonify({"success": False, "message": "User already exists"})


@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password),
    )

    user = cursor.fetchone()

    if user:
        return jsonify({"success": True, "message": "Login successful"})
    else:
        return jsonify({"success": False, "message": "Invalid credentials"}), 401


@app.route("/")
def home():
    return "Backend is running"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)