from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def json():
    marks = {
        "Saquib": 56,
        "Harry": 40,
        "Jacob": 20,
        "Micael": 44,
        "Michel": 55,
        "Rachel": 47,
    }
    values = [1, marks, 67]

    return jsonify(values)


app.run(debug=True)
