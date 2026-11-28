import os

from flask import Flask, jsonify, render_template


def create_app():
    app = Flask(__name__, template_folder="../templates")

    @app.get("/viikko5/")
    def index():
        return render_template("index.html")

    @app.get("/viikko5/health")
    def health():
        return jsonify(commit=os.environ.get("GIT_COMMIT_SHA", "local"))

    return app
