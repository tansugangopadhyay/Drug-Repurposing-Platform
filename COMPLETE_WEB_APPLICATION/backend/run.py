#!/usr/bin/env python3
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
