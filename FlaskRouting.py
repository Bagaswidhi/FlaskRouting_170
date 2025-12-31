from flask import Flask
from flask import render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/hasil", methods=["POST"])
def hasil():
    firstName = request.form.get("fname")
    lastName = request.form.get("lname")
    return render_template("hasil.html", fname = firstName, lname = lastName) 

if __name__ == "__main__":
    app.run(debug=True)