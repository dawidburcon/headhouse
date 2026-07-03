import os
from urllib.parse import quote_plus

import redis
from flask import Flask
from flask_session import Session
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError

from headhouse_library.routes import pages

load_dotenv()


def create_app():
    app = Flask(__name__)

    secret_key = os.environ.get("SECRET_KEY")
    if not secret_key:
        raise RuntimeError("SECRET_KEY environment variable is required")
    app.config["SECRET_KEY"] = secret_key

    user     = quote_plus(os.environ.get("MONGO_USER", ""))
    password = quote_plus(os.environ.get("MONGO_PASSWORD", ""))
    host     = os.environ.get("MONGO_HOST", "localhost")
    port     = os.environ.get("MONGO_PORT", "27017")
    db_name  = os.environ.get("MONGO_DB")
    auth     = os.environ.get("MONGO_AUTH_SOURCE", "admin")

    uri = f"mongodb://{user}:{password}@{host}:{port}/{db_name}?authSource={auth}"

    client = MongoClient(uri, serverSelectionTimeoutMS=5000, maxPoolSize=50)
    try:
        client.admin.command("ping")
    except ServerSelectionTimeoutError as e:
        app.logger.error(f"MongoDB connection failed: {e}")
        raise
    app.db = client[db_name]

    redis_url = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
    cache = redis.Redis.from_url(redis_url, decode_responses=True)
    session_redis = redis.Redis.from_url(redis_url, decode_responses=False)
    try:
        cache.ping()
    except redis.ConnectionError as e:
        app.logger.error(f"Redis connection failed: {e}")
        raise
    app.cache = cache

    app.config["SESSION_TYPE"] = "redis"
    app.config["SESSION_REDIS"] = session_redis
    app.config["SESSION_PERMANENT"] = False
    app.config["SESSION_USE_SIGNER"] = True
    Session(app)

    app.register_blueprint(pages)

    return app