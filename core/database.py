import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import RealDictCursor
import os

# Load environment variables from .env
load_dotenv()

# Fetch variables
USER = os.getenv("USER")
PASSWORD = os.getenv("PASSWORD")
HOST = os.getenv("HOST")
PORT = os.getenv("PORT")
DBNAME = os.getenv("DBNAME")

# Connect to the database
def get_connection():
    try:
        connection = psycopg2.connect(
            user=USER,
            password=PASSWORD,
            host=HOST,
            port=PORT,
            dbname=DBNAME,
            cursor_factory=RealDictCursor
        )
        print("Connection successful!")
    except Exception as e:
        raise ValueError(e)
    return connection

