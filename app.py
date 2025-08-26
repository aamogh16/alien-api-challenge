from flask import Flask
from database import init_database
from routes import make_routes
import requests

# starting flask application, creating database with tables, and initializing routes
app = Flask(__name__)
init_database()
make_routes(app)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8000)