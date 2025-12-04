from flask import Flask
from dotenv import load_dotenv
import os

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")
JWT_SECRET = os.getenv("JWT_SECRET")
app = Flask(__name__)

@app.route("/")
def home():
    return {"message": "Hello from Flask!"}
