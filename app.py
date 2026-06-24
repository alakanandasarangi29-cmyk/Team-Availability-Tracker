from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database table
def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        status INTEGER
    )
    """)

    conn.commit()

    # Insert sample users if table empty
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]

    if count == 0:
        users = [
            ("Alex Rivers", 1),
            ("Samantha Chen", 0),
            ("Jordan Taylor", 1),
            ("Maria Garcia", 0)
        ]

        cursor.executemany(
            "INSERT INTO users(name,status) VALUES (?,?)",
            users
        )

        conn.commit()

    conn.close()

init_db()

@app.route("/")
def home():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    conn.close()

    return render_template("index.html", users=users)

@app.route("/toggle/<int:user_id>")
def toggle(user_id):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT status FROM users WHERE id=?",
        (user_id,)
    )

    status = cursor.fetchone()[0]

    new_status = 0 if status == 1 else 1

    cursor.execute(
        "UPDATE users SET status=? WHERE id=?",
        (new_status, user_id)
    )

    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)