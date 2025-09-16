# Now create the COMPLETE_WEB_APPLICATION folder with the full platform
import shutil
import os

web_app_dest = 'FINAL_DRUG_REPURPOSING_PLATFORM/COMPLETE_WEB_APPLICATION'

# Copy the entire web application from previous work
source_dir = 'complete_drug_repurposing_platform/drug_repurposing_platform'

# Check if source exists and create basic structure
if not os.path.exists(source_dir):
    # Create the complete structure from scratch
    print("Creating complete web application structure...")
    
    # Create main directories
    os.makedirs(f'{web_app_dest}/backend/app/api', exist_ok=True)
    os.makedirs(f'{web_app_dest}/backend/app/models', exist_ok=True)
    os.makedirs(f'{web_app_dest}/backend/app/services', exist_ok=True)
    os.makedirs(f'{web_app_dest}/frontend/src/components', exist_ok=True)
    os.makedirs(f'{web_app_dest}/frontend/src/pages', exist_ok=True)
    os.makedirs(f'{web_app_dest}/frontend/src/services', exist_ok=True)
    os.makedirs(f'{web_app_dest}/frontend/src/styles', exist_ok=True)
    os.makedirs(f'{web_app_dest}/frontend/src/utils', exist_ok=True)
    os.makedirs(f'{web_app_dest}/frontend/public', exist_ok=True)

# Create docker-compose.yml - Main orchestration file
docker_compose = '''version: '3.8'

services:
  # Backend Flask API
  backend:
    build: 
      context: ./backend
      dockerfile: Dockerfile
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
      - FLASK_DEBUG=false
      - NEO4J_URI=bolt://neo4j:7687
      - NEO4J_USER=neo4j
      - NEO4J_PASSWORD=drugrepurposing123
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - neo4j
      - redis
    networks:
      - drug-repurposing-network
    restart: unless-stopped

  # Frontend React App
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    ports:
      - "3000:80"
    depends_on:
      - backend
    networks:
      - drug-repurposing-network
    restart: unless-stopped
    environment:
      - REACT_APP_API_URL=http://localhost:5000

  # Neo4j Graph Database
  neo4j:
    image: neo4j:5.13-community
    ports:
      - "7474:7474"  # HTTP
      - "7687:7687"  # Bolt
    environment:
      - NEO4J_AUTH=neo4j/drugrepurposing123
      - NEO4J_PLUGINS=["apoc", "graph-data-science"]
      - NEO4J_dbms_security_procedures_unrestricted=apoc.*,gds.*
    volumes:
      - neo4j_data:/data
      - neo4j_logs:/logs
    networks:
      - drug-repurposing-network
    restart: unless-stopped

  # Redis Cache
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    networks:
      - drug-repurposing-network
    restart: unless-stopped

volumes:
  neo4j_data:
  neo4j_logs:
  redis_data:

networks:
  drug-repurposing-network:
    driver: bridge
'''

with open(f'{web_app_dest}/docker-compose.yml', 'w') as f:
    f.write(docker_compose)

print("✅ Created Docker orchestration file")
print("   🐳 Multi-service architecture")
print("   🔧 Backend Flask API")
print("   🌐 Frontend React application")
print("   📊 Neo4j graph database")
print("   ⚡ Redis caching layer")