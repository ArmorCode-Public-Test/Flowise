import hashlib
import os
import pickle
import sqlite3
from flask import Flask, request

app = Flask(__name__)

# Rule: python.lang.security.audit.hardcoded-password / secrets
AWS_SECRET_KEY = "AKIAIOSFODNN7EXAMPLE"

@app.route("/user")
def get_user():
    username = request.args.get("username")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # Rule: python.flask.security.injection.sql.formatted-sql-query
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return str(cursor.fetchall())

@app.route("/ping")
def ping():
    target = request.args.get("ip")
    # Rule: python.lang.security.audit.dangerous-system-call
    os.system("ping -c 1 " + target)
    return "Done"

@app.route("/load", methods=["POST"])
def load_data():
    # Rule: python.lang.security.deserialization.pickle.avoid-pickle
    data = pickle.loads(request.data)
    return str(data)

def hash_password(password):
    # Rule: python.lang.security.insecure-hash-algorithms-md5
    return hashlib.md5(password.encode()).hexdigest()
