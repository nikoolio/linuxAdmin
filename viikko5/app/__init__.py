import os

import requests
from flask import Flask, jsonify, render_template, request

from .database import save_message
from .model import ask_model


def create_app():
    app = Flask(__name__, template_folder="../templates")

    @app.get("/viikko5/")
    def index():
        return render_template("index.html")

    @app.get("/viikko5/health")
    def health():
        return jsonify(commit=os.environ.get("GIT_COMMIT_SHA", "local"))

    @app.post("/viikko5/chat")
    def chat():
        data = request.get_json(silent=True) or {}
        message = data.get("message", "").strip()

        if not message:
            return jsonify(error="Kirjoita ensin viesti."), 400
        
        save_message(message, "user")

        try:
            reply = ask_model(message)
        except requests.RequestException:
            return jsonify(error="Mallipalveluun ei saatu yhteyttä."), 502
        
        save_message(reply, "assistant")

        return jsonify(reply=reply)

    return app
