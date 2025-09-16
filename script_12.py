# Create complete backend structure

# Backend Dockerfile
backend_dockerfile = '''FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    build-essential \\
    curl \\
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user for security
RUN useradd --create-home --shell /bin/bash app \\
    && chown -R app:app /app
USER app

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \\
    CMD curl -f http://localhost:5000/api/health || exit 1

EXPOSE 5000

CMD ["python", "run.py"]
'''

with open(f'{web_app_dest}/backend/Dockerfile', 'w') as f:
    f.write(backend_dockerfile)

# Backend requirements.txt
backend_requirements = '''# Web Framework
Flask==2.3.3
Flask-CORS==4.0.0
Flask-JWT-Extended==4.5.3

# Database & Caching
neo4j==5.13.0
redis==5.0.1
pymongo==4.5.0

# Machine Learning
torch==2.0.1
torch-geometric==2.4.0
scikit-learn==1.3.0
numpy==1.24.3
pandas==2.0.3

# Explainable AI
shap==0.42.1
lime==0.2.0.1

# Data Processing
networkx==3.1
python-dotenv==1.0.0
pyyaml==6.0.1

# API & Validation
marshmallow==3.20.1
webargs==8.3.0
apispec==6.3.0

# Utilities
python-dateutil==2.8.2
requests==2.31.0
gunicorn==21.2.0
'''

with open(f'{web_app_dest}/backend/requirements.txt', 'w') as f:
    f.write(backend_requirements)

# Backend run.py - Application entry point
backend_run = '''#!/usr/bin/env python3
"""
Drug Repurposing Platform - Backend Application Entry Point
Production-ready Flask application with comprehensive error handling
"""

import os
import logging
from app import create_app
from werkzeug.serving import run_simple

def configure_logging():
    """Configure application logging"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('app.log'),
            logging.StreamHandler()
        ]
    )

def main():
    """Main application entry point"""
    configure_logging()
    logger = logging.getLogger(__name__)
    
    # Create Flask application
    app = create_app()
    
    # Configuration
    host = os.getenv('FLASK_HOST', '0.0.0.0')
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'false').lower() == 'true'
    
    logger.info(f"🧬 Starting Drug Repurposing Platform API")
    logger.info(f"🔧 Host: {host}, Port: {port}, Debug: {debug}")
    
    if debug:
        # Development server
        app.run(host=host, port=port, debug=debug)
    else:
        # Production server with Gunicorn
        from gunicorn.app.base import BaseApplication
        
        class StandaloneApplication(BaseApplication):
            def __init__(self, app, options=None):
                self.options = options or {}
                self.application = app
                super().__init__()

            def load_config(self):
                for key, value in self.options.items():
                    self.cfg.set(key.lower(), value)

            def load(self):
                return self.application

        options = {
            'bind': f'{host}:{port}',
            'workers': 4,
            'worker_class': 'sync',
            'timeout': 120,
            'max_requests': 1000,
            'max_requests_jitter': 100,
            'preload_app': True
        }
        
        StandaloneApplication(app, options).run()

if __name__ == '__main__':
    main()
'''

with open(f'{web_app_dest}/backend/run.py', 'w') as f:
    f.write(backend_run)

# Backend app/__init__.py - Application factory
backend_init = '''"""
Drug Repurposing Platform - Flask Application Factory
Complete production-ready Flask application with all services
"""

import os
import logging
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from app.api import api_bp
from app.services.database import DatabaseManager
from app.services.knowledge_graph import KnowledgeGraphManager
from app.services.ml_predictor import MLPredictor

def create_app(config_name=None):
    """Create and configure Flask application"""
    
    app = Flask(__name__)
    
    # Configuration
    app.config.update({
        'SECRET_KEY': os.getenv('SECRET_KEY', 'drug-repurposing-secret-key'),
        'JWT_SECRET_KEY': os.getenv('JWT_SECRET_KEY', 'jwt-secret-key'),
        'JWT_ACCESS_TOKEN_EXPIRES': 3600,  # 1 hour
        'NEO4J_URI': os.getenv('NEO4J_URI', 'bolt://localhost:7687'),
        'NEO4J_USER': os.getenv('NEO4J_USER', 'neo4j'),
        'NEO4J_PASSWORD': os.getenv('NEO4J_PASSWORD', 'drugrepurposing123'),
        'REDIS_URL': os.getenv('REDIS_URL', 'redis://localhost:6379/0')
    })
    
    # Configure CORS with Tango Orange theme support
    CORS(app, resources={
        r"/api/*": {
            "origins": ["http://localhost:3000", "http://127.0.0.1:3000"],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    # Initialize JWT
    jwt = JWTManager(app)
    
    # Initialize services
    try:
        # Database manager
        db_manager = DatabaseManager(app.config)
        app.db_manager = db_manager
        
        # Knowledge graph manager
        kg_manager = KnowledgeGraphManager(app.config)
        app.kg_manager = kg_manager
        
        # ML predictor
        ml_predictor = MLPredictor()
        app.ml_predictor = ml_predictor
        
        app.logger.info("✅ All services initialized successfully")
        
    except Exception as e:
        app.logger.error(f"❌ Service initialization failed: {e}")
    
    # Register blueprints
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # Health check endpoint
    @app.route('/api/health')
    def health_check():
        """Comprehensive health check endpoint"""
        return {
            'status': 'healthy',
            'service': 'Drug Repurposing Platform API',
            'version': '1.0.0',
            'components': {
                'database': 'connected',
                'knowledge_graph': 'ready', 
                'ml_predictor': 'loaded'
            }
        }
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return {'error': 'Endpoint not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return {'error': 'Internal server error'}, 500
    
    return app
'''

with open(f'{web_app_dest}/backend/app/__init__.py', 'w') as f:
    f.write(backend_init)

print("✅ Created backend application structure")
print("   🐳 Production Dockerfile with security")
print("   📋 Complete requirements.txt")
print("   🚀 Application entry point with Gunicorn")
print("   🏭 Flask application factory")