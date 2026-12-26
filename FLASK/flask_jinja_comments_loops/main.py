from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def hello_world():
    marks = {
        "john": 45,
        "saurabh": 56,
        "pritish": 32,
        "rohan": 67,
        "saquib": 100,
        "lily": 67,
        "jeff": 56
    }
    return render_template("index.html", marks=marks)


app.run(debug=True)
