from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy() # Initialize the SQLAlchemy object for database interactions
migrate = Migrate() # Initialize the Migrate object for handling database migrations
