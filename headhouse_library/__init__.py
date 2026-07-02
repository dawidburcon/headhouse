import os
from flask import Flask
from dotenv import load_dotenv
from pymongo import MongoClient

from headhouse_library.routes import pages

load_dotenv()


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
    user     = os.environ.get("MONGO_USER")
    password = os.environ.get("MONGO_PASSWORD")
    host     = os.environ.get("MONGO_HOST", "localhost")
    port     = os.environ.get("MONGO_PORT", "27017")
    db       = os.environ.get("MONGO_DB")
    auth     = os.environ.get("MONGO_AUTH_SOURCE", "admin")

    uri = f"mongodb://{user}:{password}@{host}:{port}/{db}?authSource={auth}"
    app.db = MongoClient(uri)[db]

    app.register_blueprint(pages)

    return app
