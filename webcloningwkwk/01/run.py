from flask import Flask, render_template

app = Flask("__main__")

@app.route('/')
def index():
    return render_template("index.html")

@app.route("/cosplay")
def cosplay():
    return render_template("cosplay.html")

@app.route("/engdebate")
def engdebate():
    return render_template("engdebate.html")

@app.route("/jepang")
def jepang():
    return render_template("jepang.html")

@app.route("/prancis")
def prancis():
    return render_template("prancis.html")

@app.route("/programming")
def programming():
    return render_template("programming.html")

@app.route("/puisi")
def puisi():
    return render_template("puisi.html")

@app.route("/webcloning")
def webcloning():
    return render_template("webcloning.html")

if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=8000
    )