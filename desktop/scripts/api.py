# ============================ AUTOLOCAL SERVER START ============================ #

from flask import Flask, jsonify
from database import crud, database_init

conn, cur= database_init.connect_or_create_db()


app = Flask(__name__)

@app.route("/")
def hello_world():
    data = crud.read_user_login_data()
    print(data)
    comics = {
        "store": "Multiverse Comics",
        "location": "La Laguna",
        "comics": [
            {
                "id": 1,
                "title": "Spider-Man: Blue",
                "publisher": "Marvel",
                "price": 19.99,
                "stock": 12
            },
            {
                "id": 2,
                "title": "Batman: The Killing Joke",
                "publisher": "DC",
                "price": 14.50,
                "stock": 7
            },
            {
                "id": 3,
                "title": "One Piece Vol. 1",
                "publisher": "Shueisha",
                "price": 9.99,
                "stock": 25
            },
            {
                "id": 4,
                "title": "Watchmen",
                "publisher": "DC",
                "price": 24.99,
                "stock": 5
            }
        ]
    }

    return jsonify(comics)


def run_server():
    app.run(host="192.168.0.17", port=5000)    