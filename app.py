"""Members Area with Flask - CIT 313 Flask Homework.

static/index.html holds ONLY the login form. js/login.js sends the username and password
to POST /login with AJAX, and the route below answers with JSON:
    success: {"success": true,  "html": "<section>...members content...</section>"}
    failure: {"success": false, "message": "Incorrect username or password."}
"""
import os

from flask import Flask, abort, jsonify, render_template, request
from werkzeug.security import check_password_hash

import db

# static_url_path="" serves static/index.html at /index.html, static/js/login.js at /js/login.js
app = Flask(__name__, static_folder="static", static_url_path="")
app.config["DATABASE"] = os.path.join(app.instance_path, "members.sqlite")
db.init_app(app)


@app.route("/")
def home():
    return app.send_static_file("index.html")


@app.get("/login")
def login_get():
    abort(405)                            # the login check only answers POST (Method Not Allowed)


@app.post("/login")
def login():
    # TODO 1: read and .strip() the username from request.form; read the password.
    #         If either is empty, return jsonify(success=False, message="...").

    # TODO 2: find the member with a PREPARED statement (the ? placeholder):
    #         member = db.get_db().execute(
    #             "SELECT m_PasswordHash, m_DisplayName FROM member WHERE m_Username = ?", (username,)
    #         ).fetchone()

    # TODO 3: if member is None, or check_password_hash(member["m_PasswordHash"], password) is False,
    #         return success False with "Incorrect username or password." (the same message for both).

    # TODO 4: on success, build the members content from templates/members-content.html:
    #         html = render_template("members-content.html", display_name=member["m_DisplayName"])
    #         return jsonify(success=True, html=html)
    return jsonify(success=False, message="login is not written yet")


if __name__ == "__main__":
    # Codio serves the preview on port 3000, and the app must listen on 0.0.0.0
    app.run(debug=True, host="0.0.0.0", port=3000)
