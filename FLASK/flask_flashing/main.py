from flask import Flask, flash, render_template

app = Flask(__name__)

app.secret_key = "adklhjfbsdf12423445422988dsfkhvb"


@app.route("/")
def hello_world():
    return render_template("index.html")


@app.route("/logout")
def logout():
    flash('You have been logged out!', 'success')
    return render_template("logout.html")


app.run(debug=True)
