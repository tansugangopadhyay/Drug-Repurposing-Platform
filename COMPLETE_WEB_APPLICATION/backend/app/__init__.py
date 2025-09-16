from flask import Flask
from flask_cors import CORS # 1. Import this

# ... other code

def create_app():
    app = Flask(__name__)

    CORS(app) # 2. Add this line

    # ... rest of your code
    return app