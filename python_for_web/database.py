import os

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()  # reads the .env file
uri = os.environ.get('MONGODB_URI', 'mongodb://localhost:27017')

client = MongoClient(uri, connect=False, tz_aware=True, serverSelectionTimeoutMS=5000)
db = client['thirty_days_of_python']
