import json
from flask import Flask, jsonify

app = Flask(__name__)

with open("data.json") as f:
    users = json.load(f)

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

if __name__ == "__main__":
    app.run(debug=True)