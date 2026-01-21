from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"   # required for sessions


# ---------- DATABASE CONNECTION ----------
def get_db():
    return sqlite3.connect("database.db")


# ---------- HOME ----------
@app.route("/")
def home():
    return redirect("/login")


# ---------- LOGIN ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        c = conn.cursor()
        c.execute(
            "SELECT user_id, name, role FROM users WHERE email=? AND password=?",
            (email, password)
        )
        user = c.fetchone()
        conn.close()

        if user:
            session["user_id"] = user[0]
            session["name"] = user[1]
            session["role"] = user[2]

            if user[2] == "faculty":
                return redirect("/faculty")
            else:
                return redirect("/student")

        return "Invalid login"

    return render_template("login.html")


# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


# ---------- FACULTY DASHBOARD ----------
@app.route("/faculty")
def faculty_dashboard():
    if session.get("role") != "faculty":
        return redirect("/login")

    conn = get_db()
    c = conn.cursor()
    c.execute(
        "SELECT post_id, title, timestamp FROM posts WHERE faculty_id=?",
        (session["user_id"],)
    )
    posts = c.fetchall()
    conn.close()

    return render_template("faculty_dashboard.html", posts=posts)


# ---------- CREATE POST ----------
@app.route("/create_post", methods=["GET", "POST"])
def create_post():
    if session.get("role") != "faculty":
        return redirect("/login")

    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]

        conn = get_db()
        c = conn.cursor()
        c.execute(
            "INSERT INTO posts (title, content, faculty_id) VALUES (?, ?, ?)",
            (title, content, session["user_id"])
        )
        conn.commit()
        conn.close()

        return redirect("/faculty")

    return render_template("create_post.html")


# ---------- STUDENT DASHBOARD ----------
@app.route("/student")
def student():
    if session.get("role") != "student":
        return redirect("/login")

    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("""
    SELECT 
        posts.post_id,
        posts.title,
        posts.content,
        posts.timestamp,
        CASE 
            WHEN post_views.view_id IS NULL THEN 0
            ELSE 1
        END AS is_read
    FROM posts
    LEFT JOIN post_views
        ON posts.post_id = post_views.post_id
        AND post_views.student_id = ?
    ORDER BY posts.timestamp DESC
    """, (session["user_id"],))

    posts = c.fetchall()
    conn.close()

    return render_template("student_dashboard.html", posts=posts)

# ---------- MARK POST AS READ ----------


@app.route("/mark_read/<int:post_id>")
def mark_read(post_id):
    if session.get("role") != "student":
        return redirect("/login")

    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("""
        SELECT * FROM post_views
        WHERE post_id=? AND student_id=?
    """, (post_id, session["user_id"]))

    if not c.fetchone():
        c.execute("""
            INSERT INTO post_views (post_id, student_id)
            VALUES (?, ?)
        """, (post_id, session["user_id"]))

    conn.commit()
    conn.close()

    return redirect("/student")


# ---------- VIEW READ STUDENTS ----------
@app.route("/view_reads/<int:post_id>")
def view_reads(post_id):
    if session.get("role") != "faculty":
        return redirect("/login")

    conn = get_db()
    c = conn.cursor()
    c.execute("""
        SELECT u.name, pv.read_at
        FROM post_views pv
        JOIN users u ON pv.student_id = u.user_id
        WHERE pv.post_id=?
    """, (post_id,))

    reads = c.fetchall()
    conn.close()

    return render_template("view_reads.html", reads=reads)


# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)