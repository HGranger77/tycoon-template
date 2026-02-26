from flask import Flask
from datetime import timedelta
from .clock import start_clock_thread
from .routes import register_routes

app = Flask(__name__)
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=365)


# STATE
basic_resources = {
    "wood": 0,
    "stone": 0,
    "gold": 0
}


# Initialize routes and clock
register_routes(app, basic_resources)
start_clock_thread(basic_resources)
