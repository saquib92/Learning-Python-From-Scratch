from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def hello_world():
    name = "Saquib"
    token = 67000
    if "name" in request.args:
        name = request.args['name']
    if "tokens" in request.args:
        token = request.args['tokens']
    return render_template("index.html", name=name, token=token)


app.run(debug=True)
