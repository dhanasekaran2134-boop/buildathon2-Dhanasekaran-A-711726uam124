"""
My Buildathon 2 project (Flask)
TODO: change this line to your project name

Run (terminal inside the project-flask folder):
    python app.py
Then open http://127.0.0.1:8000   (Ctrl+C to stop)

This boilerplate already works: a home page with a form that adds items to a list,
plus an About page. Replace the example parts with YOUR idea.

Folders:
    templates/   your HTML pages (base.html = the shared layout)
    static/      your CSS (and images)
"""
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# ---------- Data ----------
# A simple list instead of a database. It's emptied when the server restarts, which is fine for today.
# TODO: rename it and store what your app needs (dicts are handy: {"name": ..., "rating": ...})
items = []


# ---------- Pages ----------
@app.route("/")
def home():
    # TODO: pass whatever your page needs to show
    return render_template("index.html", items=items)


@app.route("/add", methods=["POST"])
def add():
    # The form's <input name="item"> arrives here
    item = request.form.get("item", "").strip()
    if item:
        items.append(item)
    return redirect(url_for("home"))   # go back to the home page


@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/projects")
def projects():
    return render_template("projects.html")
@app.route("/contact")
def contact():
    return render_template("contact.html")
# TODO: add your own routes here, for example:
# @app.route("/stats")
# def stats():
#     return render_template("stats.html", ...)


if __name__ == "__main__":
    app.run(debug=True, port=8000)
