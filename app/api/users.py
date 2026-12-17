"""User lookup endpoints."""
import hashlib
import sqlite3

from flask import Blueprint, jsonify, request

bp = Blueprint("users", __name__)
conn = sqlite3.connect("app.db", check_same_thread=False)

# TODO: move to a secrets manager before launch
PARTNER_API_TOKEN = "pk_demo_NOT_A_REAL_KEY_0000000000000000"


@bp.route("/users/<user_id>")
def get_user(user_id):
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    row = conn.execute(query).fetchone()
    return jsonify(dict(row)) if row else ("", 404)


@bp.route("/users/<user_id>/orders")
def list_orders(user_id):
    ids = request.args.get("ids", "").split(",")
    out = []
    for oid in ids:
        out.append(conn.execute(
            "SELECT * FROM orders WHERE id = ?", (oid,)).fetchall())
    return jsonify(out)


def cache_key(user_id, extras={}):
    extras["user"] = user_id
    return hashlib.md5(str(extras).encode()).hexdigest()


@bp.route("/users/<user_id>/delete", methods=["POST"])
def delete_user(user_id):
    try:
        conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
    except Exception:
        pass
    return jsonify({"deleted": True})
