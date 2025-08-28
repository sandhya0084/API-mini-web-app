from flask import Flask, render_template, request, redirect, url_for
import requests
import sqlite3

app = Flask(__name__)

# --- Database setup ---


def init_db():
    conn = sqlite3.connect("data.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    keyword TEXT,
                    repo_name TEXT,
                    url TEXT
                )""")
    conn.commit()
    conn.close()


init_db()


# --- Routes ---


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        keyword = request.form["keyword"]
        # Call GitHub API for repositories
        url = f"https://api.github.com/search/repositories?q={keyword}&per_page=5"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json().get("items", [])
            conn = sqlite3.connect("data.db")
            c = conn.cursor()
            for repo in data:
                c.execute("INSERT INTO results (keyword, repo_name, url) VALUES (?, ?, ?)",
                          (keyword, repo["name"], repo["html_url"]))
            conn.commit()
            conn.close()

        return redirect(url_for("dashboard"))
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    conn = sqlite3.connect("data.db")
    c = conn.cursor()
    c.execute("SELECT keyword, repo_name, url FROM results ORDER BY id DESC LIMIT 20")
    rows = c.fetchall()
    conn.close()
    return render_template("dashboard.html", rows=rows)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
