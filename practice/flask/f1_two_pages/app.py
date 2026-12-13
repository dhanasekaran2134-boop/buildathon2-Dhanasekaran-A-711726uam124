from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Home</h1>
    <p>Welcome to my first Flask site.</p>
    <a href="/about">Go to About</a>
    """


@app.route("/about")
def about():
    return """
    <h1>About</h1>
    <p>This page is about me.</p>
    <a href="/">Back to Home</a>
    """


if __name__ == "__main__":
    app.run(port=8000, debug=True)