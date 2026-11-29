import os

import secrets

import requests
from flask import Flask, jsonify, render_template, request, session

from .database import load_messages, save_message
from .model import ask_model


def create_app():
    app = Flask(__name__, template_folder="../templates")

    # Aseta tämä palvelimella ympäristömuuttujana.
    # Älä käytä tuotannossa tunnettua oletusarvoa.
    app.secret_key = os.environ["FLASK_SECRET_KEY"]
    app.config["SESSION_PERMANENT"] = False
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    # Ota käyttöön tuotannossa, jos sivusto käyttää HTTPS:ää.
    app.config["SESSION_COOKIE_SECURE"] = False

    def get_conversation_id():
        if "conversation_id" not in session:
            session["conversation_id"] = secrets.token_urlsafe(32)
        return session["conversation_id"]

    @app.get("/viikko5/")
    def index():
        return render_template("index.html")

    @app.get("/viikko5/health")
    def health():
        return jsonify(commit=os.environ.get("GIT_COMMIT_SHA", "local"))

    @app.get("/viikko5/history")
    def history():
        conversation_id = get_conversation_id()
        messages = load_messages(conversation_id)
        return jsonify(messages)

    @app.post("/viikko5/chat")
    def chat():
        data = request.get_json(silent=True) or {}
        message = data.get("message", "").strip()

        if not message:
            return jsonify(error="Kirjoita ensin viesti."), 400

        conversation_id = get_conversation_id()
        save_message(message, "user", conversation_id)

        try:
            reply = ask_model(message)
        except requests.RequestException:
            return jsonify(error="Mallipalveluun ei saatu yhteyttä."), 502
        
        save_message(reply, "assistant", conversation_id)

        return jsonify(reply=reply)

    return app
