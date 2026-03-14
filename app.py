from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/video1")
def video1():
    return render_template("video1.html")
@app.route("/video2")
def video2():
    return render_template("video2.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
