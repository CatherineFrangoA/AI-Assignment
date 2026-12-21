
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    regno = request.form["regno"]
    action = request.form["action"]

    return render_template(
        "result.html",
        name=name,
        regno=regno,
        action=action
    )

if __name__ == "__main__":
    app.run(debug=True)
