from flask import Flask, abort, jsonify

from app.user_repository import get_user

app = Flask(__name__)


@app.get("/users/<int:user_id>")
def read_user(user_id: int):
    user = get_user(user_id)
    if user is None:
        abort(404)
    return jsonify(dict(user))

@app.get("/users/search")
def search():
    name = request.args.get("name", "")
    return jsonify([dict(u) for u in search_users(name)])