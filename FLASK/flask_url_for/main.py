from flask import Flask, render_template

# app = Flask(__name__, static_url_path="/public") This is how you change your static url path; for path '/' should be presentk
# This is how you change your static folder location; for folder remove front slash '/'
app = Flask(__name__, static_folder="assets", static_url_path="/static")


@app.route("/")
def hello_world():
    return render_template('index.html')


app.run(debug=True)
