from flask import Flask, redirect, url_for

app = Flask(__name__)

android = 0
ios = 0
huawei = 0
kaios = 0

@app.route("/")
def home():
    total = android + ios + huawei + kaios

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>OS Survey</title>
        <style>
            body {{
                background-color: lightblue;
                text-align: center;
                font-family: Arial;
                padding-top: 100px;
            }}

            button {{
                font-size: 24px;
                font-weight: bold;
                width: 180px;
                height: 100px;
                margin: 10px;
                background-color: brown;
                color: lightblue;
                border: none;
                border-radius: 15px;
                cursor: pointer;
            }}

            button:hover {{
                opacity: 0.8;
            }}

            h1 {{
                margin-bottom: 40px;
            }}
        </style>
    </head>
    <body>

        <h1>OS Survey</h1>

        <form action="/vote/android">
            <button>Android</button>
        </form>

        <form action="/vote/ios">
            <button>iOS</button>
        </form>

        <form action="/vote/huawei">
            <button>Huawei</button>
        </form>

        <form action="/vote/kaios">
            <button>KaiOS</button>
        </form>

        <h2>Current Results</h2>

        <p>Android: {android}</p>
        <p>iOS: {ios}</p>
        <p>Huawei: {huawei}</p>
        <p>KaiOS: {kaios}</p>

        <h3>Total Responses: {total}</h3>

    </body>
    </html>
    """

@app.route("/vote/android")
def vote_android():
    global android
    android += 1
    return redirect(url_for("home"))

@app.route("/vote/ios")
def vote_ios():
    global ios
    ios += 1
    return redirect(url_for("home"))

@app.route("/vote/huawei")
def vote_huawei():
    global huawei
    huawei += 1
    return redirect(url_for("home"))

@app.route("/vote/kaios")
def vote_kaios():
    global kaios
    kaios += 1
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)