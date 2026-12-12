import os # Import the os module for accessing environment variables
from dotenv import load_dotenv # Import load_dotenv for loading environment variables from a .env file

load_dotenv() # Load environment variables from the .env file

class Config:
    # Database connection URI
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:postgres@localhost:5432/revoshop_db",
    )
    # Disable SQLAlchemy event system to save resources
    SQLALCHEMY_TRACK_MODIFICATIONS = False