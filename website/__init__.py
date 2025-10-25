# This will make the website folder a python package
# On importing the website folder everything inside this file will run automatically

from flask import Flask


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "demha naffa"
    return app
