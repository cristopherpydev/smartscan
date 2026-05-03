# ============================ AUTOLOCAL SERVER START ============================ #

from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "This route is meant to be served as an API endpoint."


def run_server():
    app.run(host="192.168.0.17", port=5000)    