
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>College FAQ helper</h1><p>It works</p>"

@app.route("/about")
def about():
    return "<h1>About College FAQ Helper</h1><p>This is a simple Flask app for helping students with college FAQs.</p>"

@app.route("/about/<name>")
def about_name(name):
    return f"<h1>Built by {name}</h1>"

if __name__ == "__main__":
    app.run(debug=True, port=5000)
