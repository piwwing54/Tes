#!/bin/bash
# 🚀 CYBER CRACK PRO v5.0 - COMPLETE SYSTEM SETUP
# All-in-one setup script for the complete system with dual AI integration

set -e  # Exit on any error

echo "==============================================="
echo "🚀 CYBER CRACK PRO v5.0 - COMPLETE SETUP"
echo "==============================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Print colored status messages
print_success() { echo -e "${GREEN}✅${NC} $1"; }
print_error() { echo -e "${RED}❌${NC} $1"; }
print_warning() { echo -e "${YELLOW}⚠️${NC} $1"; }
print_info() { echo -e "${BLUE}ℹ️${NC} $1"; }
print_step() { echo -e "${PURPLE}🔹${NC} $1"; }

# Configuration
PROJECT_DIR="cyber-crack-pro"
UPLOAD_DIR="uploads"
RESULTS_DIR="results"
MODELS_DIR="models"
TOOLS_DIR="tools"
TEMP_DIR="temp"
STATIC_DIR="frontend/static"
SSL_DIR="ssl"

# Create directories
print_step "Creating project structure..."
mkdir -p $PROJECT_DIR/{frontend,brain,core,security,database,orchestrator,testing,kubernetes,monitoring,nginx,ssl,logs,$UPLOAD_DIR,$RESULTS_DIR,$MODELS_DIR,$TOOLS_DIR,$TEMP_DIR}
cd $PROJECT_DIR

# Create core engine directories
mkdir -p core/{go-analyzer,rust-cracker/src,cpp-breaker/src,java-dex/src/main/java/com/cybercrack,python-bridge}

print_success "Project directories created"

# Install system dependencies
print_step "Installing system dependencies..."

if command -v apt-get &> /dev/null; then
    # Ubuntu/Debian
    apt-get update -qq
    apt-get install -y -qq \
        curl wget git unzip zip \
        python3 python3-pip python3-venv \
        openjdk-17-jdk \
        nodejs npm \
        docker.io docker-compose-plugin \
        redis-server postgresql postgresql-contrib \
        nginx certbot \
        build-essential cmake \
        ca-certificates gnupg software-properties-common apt-transport-https \
        golang rustc cargo \
        jq rsync screen tmux
elif command -v yum &> /dev/null; then
    # CentOS/RHEL
    yum update -y -q
    yum install -y -q \
        curl wget git unzip zip \
        python3 python3-pip \
        java-17-openjdk-devel \
        nodejs npm \
        docker \
        redis postgresql-server postgresql-contrib \
        nginx \
        gcc gcc-c++ make cmake \
        jq rsync screen tmux
else
    print_warning "Unsupported OS, please install dependencies manually"
fi

print_success "System dependencies installed"

# Install Docker if needed
if ! command -v docker &> /dev/null; then
    print_step "Installing Docker..."
    curl -fsSL https://get.docker.com -o get-docker.sh
    sh get-docker.sh
    rm get-docker.sh
    systemctl enable docker
    systemctl start docker
    print_success "Docker installed and started"
else
    print_info "Docker already installed: $(docker --version | cut -d' ' -f3-)"
fi

# Install Docker Compose if needed
if ! command -v docker-compose &> /dev/null; then
    print_step "Installing Docker Compose..."
    DOCKER_CONFIG=${DOCKER_CONFIG:-$HOME/.docker}
    mkdir -p $DOCKER_CONFIG/plugins
    curl -SL https://github.com/docker/compose/releases/latest/download/docker-compose-linux-$(uname -m) -o $DOCKER_CONFIG/plugins/docker-compose
    chmod +x $DOCKER_CONFIG/plugins/docker-compose
    print_success "Docker Compose installed"
else
    print_info "Docker Compose already installed: $(docker-compose --version 2>/dev/null || echo 'N/A')"
fi

# Create requirements.txt
print_step "Creating Python requirements..."
cat > requirements.txt << 'EOF'
# Core dependencies
requests>=2.31.0
aiohttp>=3.9.0
aiogram==2.25.1
redis>=5.0.0
psycopg2-binary>=2.9.7
fastapi>=0.104.1
uvicorn>=0.24.0
pydantic>=2.5.0

# AI & Machine Learning
torch>=2.1.0
transformers>=4.35.0
scikit-learn>=1.3.0
numpy>=1.24.0
pandas>=2.1.0

# APK Analysis
androguard>=3.3.5
yara-python>=4.3.0
lief>=0.14.0

# Security
pycryptodome>=3.18.0
cryptography>=41.0.0

# Performance
psutil>=5.9.5
aiofiles>=23.2.0
asyncio-mqtt>=0.12.1

# Utilities
python-dotenv>=1.0.0
pyyaml>=6.0
click>=8.1.0
tqdm>=4.66.0
colorama>=0.4.6
docker>=6.1.0
kubernetes>=28.1.0

# Testing
pytest>=7.4.0
pytest-asyncio>=0.21.0
pytest-cov>=4.1.0
EOF

print_success "Requirements.txt created"

# Install Python dependencies
print_step "Installing Python dependencies..."
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

print_success "Python dependencies installed"

# Create environment file
print_step "Creating environment configuration..."
cat > .env << 'EOF'
# CYBER CRACK PRO v5.0 Configuration

# Telegram Bot
TELEGRAM_BOT_TOKEN=8548539065:AAHLcyMQKHimwo1cLTuUKZl8OR1xngL_GeI

# AI API Keys (ADD YOURS HERE!)
DEEPSEEK_API_KEY=your_deepseek_api_key_here
WORMGPT_API_KEY=your_wormgpt_api_key_here

# Database
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=cybercrackpro
POSTGRES_USER=cracker
POSTGRES_PASSWORD=securepassword123

# Redis
REDIS_URL=redis://localhost:6379
REDIS_PASSWORD=redispassword123

# API Gateway
API_GATEWAY_URL=http://localhost:3000
ORCHESTRATOR_URL=http://localhost:5000

# Engine URLs
GO_ENGINE_URL=http://go-analyzer:8080
RUST_ENGINE_URL=http://rust-cracker:8081
CPP_ENGINE_URL=http://cpp-breaker:8082
JAVA_ENGINE_URL=http://java-dex:8083
PYTHON_ENGINE_URL=http://python-bridge:8084

# Performance
MAX_CONCURRENT_JOBS=50
MAX_WORKERS=30
UPLOAD_LIMIT_MB=500
PROCESSING_TIMEOUT=600
CACHE_TTL=3600

# Security
ENCRYPTION_KEY=abcd1234efgh5678ijkl9012mnop3456
JWT_SECRET=xyz789uvw456rst123qpr890nop567klm234jkh098asd654fgh321bnm987poi654lkj
API_KEY=api-xxx-cyber-crack-api-key-123456789

# AI Configuration
AI_TEMPERATURE=0.3
AI_MAX_TOKENS=2048
DEEPSEEK_MODEL=deepseek-chat
WORMGPT_MODEL=wormgpt-v2

# Feature Flags
ENABLE_AI_ANALYSIS=true
ENABLE_DUAL_AI=true
ENABLE_GPU_ACCELERATION=true
ENABLE_DOCKER_SUPPORT=true
ENABLE_KUBERNETES=false

# Monitoring
PROMETHEUS_ENABLED=true
PROMETHEUS_PORT=9090
GRAFANA_URL=http://localhost:3001
GRAFANA_ADMIN_PASSWORD=admin123

# Testing
ENABLE_STABILITY_TESTS=true
ENABLE_FUNCTIONALITY_TESTS=true
ENABLE_SECURITY_TESTS=true
ENABLE_PERFORMANCE_TESTS=true
EOF

print_success "Environment file created"

# Create Go module file
print_step "Creating Go analyzer module..."
cat > core/go-analyzer/go.mod << 'EOF'
module go-analyzer

go 1.21

require (
    github.com/gin-gonic/gin v1.9.1
    github.com/go-redis/redis/v8 v8.11.5
    github.com/lib/pq v1.10.9
    github.com/golang-jwt/jwt/v4 v4.5.0
    golang.org/x/crypto v0.14.0
    golang.org/x/net v0.15.0
    golang.org/x/sys v0.13.0
    github.com/rs/zerolog v1.30.0
)

replace (
    golang.org/x/crypto => golang.org/x/crypto v0.14.0
    golang.org/x/net => golang.org/x/net v0.15.0
)
EOF

print_success "Go module created"

# Create Rust Cargo file
print_step "Creating Rust cracker configuration..."
cat > core/rust-cracker/Cargo.toml << 'EOF'
[package]
name = "rust-cracker"
version = "3.0.0"
edition = "2021"

[dependencies]
tokio = { version = "1.0", features = ["full"] }
serde = { version = "1.0", features = ["derive"] }
serde_json = "1.0"
aiohttp = "0.8"
redis = "0.24"
async-std = "1.12"
futures = "0.3"
regex = "1.0"
async-stream = "0.3"
pin-project = "1.0"
paste = "1.0"
proc-macro2 = "1.0"
quote = "1.0"
syn = { version = "2.0", features = ["full"] }
bytes = "1.0"

[profile.release]
opt-level = 3
lto = true
codegen-units = 1
panic = "abort"
strip = true
EOF

print_success "Rust Cargo configuration created"

# Create Java Maven file
print_step "Creating Java DEX configuration..."
cat > core/java-dex/pom.xml << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>

    <groupId>com.cybercrack</groupId>
    <artifactId>java-dex-cracker</artifactId>
    <version>3.0.0</version>
    <packaging>jar</packaging>

    <properties>
        <maven.compiler.source>17</maven.compiler.source>
        <maven.compiler.target>17</maven.compiler.target>
        <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    </properties>

    <dependencies>
        <dependency>
            <groupId>org.json</groupId>
            <artifactId>json</artifactId>
            <version>20230227</version>
        </dependency>
        <dependency>
            <groupId>commons-io</groupId>
            <artifactId>commons-io</artifactId>
            <version>2.11.0</version>
        </dependency>
        <dependency>
            <groupId>org.apache.commons</groupId>
            <artifactId>commons-lang3</artifactId>
            <version>3.12.0</version>
        </dependency>
        <dependency>
            <groupId>com.fasterxml.jackson.core</groupId>
            <artifactId>jackson-databind</artifactId>
            <version>2.15.0</version>
        </dependency>
        <dependency>
            <groupId>redis.clients</groupId>
            <artifactId>jedis</artifactId>
            <version>4.3.0</version>
        </dependency>
        <dependency>
            <groupId>org.postgresql</groupId>
            <artifactId>postgresql</artifactId>
            <version>42.6.0</version>
        </dependency>
        <dependency>
            <groupId>com.squareup.okhttp3</groupId>
            <artifactId>okhttp</artifactId>
            <version>4.10.0</version>
        </dependency>
        <dependency>
            <groupId>net.dongliu</groupId>
            <artifactId>apk-parser</artifactId>
            <version>2.6.10</version>
        </dependency>
        <dependency>
            <groupId>org.smali</groupId>
            <artifactId>smali</artifactId>
            <version>2.5.2</version>
        </dependency>
        <dependency>
            <groupId>org.ow2.asm</groupId>
            <artifactId>asm</artifactId>
            <version>9.5</version>
        </dependency>
        <dependency>
            <groupId>org.bouncycastle</groupId>
            <artifactId>bcprov-jdk15on</artifactId>
            <version>1.70</version>
        </dependency>
    </dependencies>

    <build>
        <plugins>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <version>3.11.0</version>
                <configuration>
                    <source>17</source>
                    <target>17</target>
                </configuration>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-shade-plugin</artifactId>
                <version>3.4.1</version>
                <executions>
                    <execution>
                        <phase>package</phase>
                        <goals>
                            <goal>shade</goal>
                        </goals>
                    </execution>
                </executions>
            </plugin>
        </plugins>
    </build>
</project>
EOF

print_success "Java Maven configuration created"

# Create C++ CMake file
print_step "Creating C++ breaker configuration..."
cat > core/cpp-breaker/CMakeLists.txt << 'EOF'
cmake_minimum_required(VERSION 3.18)
project(cpp-breaker)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Find CUDA
find_package(CUDA REQUIRED)

# Find OpenCV for image processing
find_package(OpenCV REQUIRED)

# Find OpenSSL for crypto operations
find_package(OpenSSL REQUIRED)

# Find Redis libraries
find_package(PkgConfig REQUIRED)
pkg_check_modules(REDIS REQUIRED hiredis)

# Add executable
add_executable(cpp-breaker
    src/main.cpp
    src/gpu_matcher.cu
    src/pattern_engine.cpp
    src/simd_scanner.cpp
    src/apk_processor.cpp
)

# Set CUDA architecture
set_property(TARGET cpp-breaker PROPERTY CUDA_ARCHITECTURES 60 61 70 75 80 86)

# Link libraries
target_link_libraries(cpp-breaker
    ${OpenCV_LIBS}
    ${OPENSSL_LIBRARIES}
    ${REDIS_LIBRARIES}
    ${CUDA_LIBRARIES}
    pthread
    dl
    rt
)

target_include_directories(cpp-breaker PRIVATE
    ${OpenCV_INCLUDE_DIRS}
    ${REDIS_INCLUDE_DIRS}
    ${CUDA_INCLUDE_DIRS}
)

# CUDA properties
set_target_properties(cpp-breaker PROPERTIES
    CUDA_RUNTIME_LIBRARY Shared
)
EOF

print_success "C++ CMake configuration created"

# Create Docker Compose
print_step "Creating Docker Compose configuration..."
cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  # Redis for caching and queue
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    command: redis-server --appendonly yes --requirepass ${REDIS_PASSWORD:-defaultpassword}
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 3

  # PostgreSQL for database
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: ${POSTGRES_DB:-cybercrackpro}
      POSTGRES_USER: ${POSTGRES_USER:-cracker}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-securepassword123}
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./database/postgres_schema.sql:/docker-entrypoint-initdb.d/init.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U cracker"]
      interval: 10s
      timeout: 5s
      retries: 3

  # Go Analyzer
  go-analyzer:
    build: ./core/go-analyzer
    ports:
      - "8080:8080"
    environment:
      - REDIS_URL=redis://redis:6379
      - GIN_MODE=release
      - GOMAXPROCS=4
    volumes:
      - ./uploads:/uploads
      - ./tools:/tools
    depends_on:
      redis:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8080/health"]
      interval: 10s
      timeout: 5s
      retries: 3
    deploy:
      resources:
        limits:
          cpus: '4'
          memory: 4G'
        reservations:
          cpus: '2'
          memory: 2G

  # Rust Cracker
  rust-cracker:
    build: ./core/rust-cracker
    ports:
      - "8081:8081"
    environment:
      - REDIS_URL=redis://redis:6379
      - RUST_LOG=info
    volumes:
      - ./uploads:/uploads
    depends_on:
      redis:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8081/health"]
      interval: 10s
      timeout: 5s
      retries: 3
    deploy:
      resources:
        limits:
          cpus: '3'
          memory: 2G'
        reservations:
          cpus: '1.5'
          memory: 1G

  # C++ Breaker (with GPU)
  cpp-breaker:
    build: ./core/cpp-breaker
    ports:
      - "8082:8082"
    runtime: nvidia  # Requires NVIDIA Docker
    environment:
      - REDIS_URL=redis://redis:6379
      - CUDA_VISIBLE_DEVICES=0
    volumes:
      - ./uploads:/uploads
    depends_on:
      redis:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8082/health"]
      interval: 10s
      timeout: 5s
      retries: 3
    deploy:
      resources:
        limits:
          cpus: '8'
          memory: 8G
        reservations:
          cpus: '4'
          memory: 4G

  # Java DEX
  java-dex:
    build: ./core/java-dex
    ports:
      - "8083:8083"
    environment:
      - REDIS_URL=redis://redis:6379
      - POSTGRES_HOST=postgres
      - JAVA_OPTS=-Xmx4g -Xms2g
    volumes:
      - ./uploads:/uploads
      - ./tools:/tools
    depends_on:
      - redis
      - postgres
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8083/health"]
      interval: 10s
      timeout: 5s
      retries: 3
    deploy:
      resources:
        limits:
          cpus: '4'
          memory: 6G'
        reservations:
          cpus: '2'
          memory: 3G

  # Python Bridge (AI Integration)
  python-bridge:
    build: ./core/python-bridge
    ports:
      - "8084:8084"
    environment:
      - REDIS_URL=redis://redis:6379
      - ORCHESTRATOR_URL=http://orchestrator:5000
      - DEEPSEEK_API_KEY=${DEEPSEEK_API_KEY}
      - WORMGPT_API_KEY=${WORMGPT_API_KEY}
    volumes:
      - ./uploads:/app/uploads
      - ./models:/app/models
    depends_on:
      - redis
      - orchestrator
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8084/health"]
      interval: 10s
      timeout: 5s
      retries: 3
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G'
        reservations:
          cpus: '1'
          memory: 1G

  # Main Orchestrator (AI Coordinator)
  orchestrator:
    build: ./orchestrator
    ports:
      - "5000:5000"
    environment:
      - REDIS_URL=redis://redis:6379
      - POSTGRES_URL=postgresql://cracker:${POSTGRES_PASSWORD:-securepassword123}@postgres:5432/cybercrackpro
      - DEEPSEEK_API_KEY=${DEEPSEEK_API_KEY}
      - WORMGPT_API_KEY=${WORMGPT_API_KEY}
      - GO_ENGINE_URL=http://go-analyzer:8080
      - RUST_ENGINE_URL=http://rust-cracker:8081
      - CPP_ENGINE_URL=http://cpp-breaker:8082
      - JAVA_ENGINE_URL=http://java-dex:8083
      - PYTHON_ENGINE_URL=http://python-bridge:8084
    volumes:
      - ./uploads:/app/uploads
      - ./results:/app/results
    depends_on:
      - go-analyzer
      - rust-cracker
      - cpp-breaker
      - java-dex
      - python-bridge
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/health"]
      interval: 10s
      timeout: 5s
      retries: 3
    deploy:
      resources:
        limits:
          cpus: '4'
          memory: 4G'
        reservations:
          cpus: '2'
          memory: 2G

  # Telegram Bot
  telegram-bot:
    build: ./frontend
    environment:
      - TELEGRAM_BOT_TOKEN=${TELEGRAM_BOT_TOKEN}
      - ORCHESTRATOR_URL=http://orchestrator:5000
      - REDIS_URL=redis://redis:6379
      - AI_ENABLED=true
    volumes:
      - ./uploads:/app/uploads
    depends_on:
      - orchestrator
    restart: unless-stopped

  # Web Dashboard
  web-dashboard:
    build: ./frontend
    ports:
      - "8000:8000"
    environment:
      - ORCHESTRATOR_URL=http://orchestrator:5000
      - REDIS_URL=redis://redis:6379
      - MAX_UPLOAD_SIZE=${UPLOAD_LIMIT_MB:-500}
    volumes:
      - ./uploads:/app/uploads
    depends_on:
      - orchestrator

  # Monitoring (Prometheus + Grafana)
  prometheus:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
      - '--web.console.libraries=/etc/prometheus/console_libraries'
      - '--web.console.templates=/etc/prometheus/consoles'
      - '--storage.tsdb.retention.time=200h'
      - '--web.enable-lifecycle'
    restart: unless-stopped

  grafana:
    image: grafana/grafana
    ports:
      - "3001:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=${GRAFANA_ADMIN_PASSWORD:-admin123}
    volumes:
      - grafana_data:/var/lib/grafana
      - ./monitoring/dashboards:/etc/grafana/provisioning/dashboards
      - ./monitoring/datasources:/etc/grafana/provisioning/datasources
    depends_on:
      - prometheus
    restart: unless-stopped

volumes:
  redis_data:
  postgres_data:
  prometheus_data:
  grafana_data:
  uploads:
  results:
EOF

print_success "Docker Compose created"

# Create brain/orchestrator.py
print_step "Creating brain orchestrator..."
cat > brain/orchestrator.py << 'EOF'
#!/usr/bin/env python3
"""
🧠 CYBER CRACK PRO - AI Orchestrator
Main orchestrator with dual AI integration (DeepSeek + WormGPT)
"""

import asyncio
import logging
import json
import os
from typing import Dict, List, Any, Optional
from pathlib import Path
from datetime import datetime
import aiohttp
import redis.asyncio as redis
from enum import Enum

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class CrackCategory(Enum):
    LOGIN_BYPASS = "login_bypass"
    IAP_CRACK = "iap_crack"
    GAME_MODS = "game_mods"
    PREMIUM_UNLOCK = "premium_unlock"
    ROOT_JAILBREAK = "root_jailbreak"
    LICENSE_CRACK = "license_crack"
    SYSTEM_MODS = "system_mods"
    MEDIA_CRACK = "media_crack"
    DATA_EXTRACTION = "data_extraction"
    NETWORK_BYPASS = "network_bypass"
    PERFORMANCE_BOOST = "performance_boost"
    AI_ENHANCED = "ai_enhanced"
    ADS_REMOVAL = "ads_removal"
    CUSTOM_CRACK = "custom_crack"
    AUTO_DETECT = "auto_detect"

class AIAnalyzer:
    """AI analyzer with dual API integration"""
    
    def __init__(self):
        self.deepseek_url = "https://api.deepseek.com/chat/completions"
        self.wormgpt_url = "https://camillecyrm.serv00.net/Deep.php"
        self.deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
        self.wormgpt_api_key = os.getenv("WORMGPT_API_KEY")
        self.session = None
        
    async def initialize(self):
        """Initialize AI analyzer"""
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=120)
        )
        logger.info("AI Analyzer initialized with dual AI APIs")
    
    async def analyze_with_both_ais(self, apk_info: str, category: str) -> Dict[str, Any]:
        """Analyze with both DeepSeek and WormGPT simultaneously"""
        logger.info("🤖 Starting dual AI analysis...")
        
        # Prepare tasks
        tasks = []
        
        # DeepSeek analysis task
        if self.deepseek_api_key:
            tasks.append(self._analyze_with_deepseek(apk_info, category))
        
        # WormGPT analysis task
        if self.wormgpt_api_key:
            tasks.append(self._analyze_with_wormgpt(apk_info, category))
        
        # Run tasks concurrently
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        analysis_result = {
            "success": True,
            "deepseek_results": {},
            "wormgpt_results": {},
            "combined_insights": {},
            "overall_confidence": 0.0,
            "recommended_fixes": [],
            "vulnerabilities_found": [],
            "processing_time": 0
        }
        
        start_time = time.time()
        
        # Process results
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                logger.error(f"AI {i} analysis failed: {result}")
                analysis_result["success"] = False
            else:
                if i == 0 and self.deepseek_api_key:  # DeepSeek result
                    analysis_result["deepseek_results"] = result
                elif i == 1 and self.wormgpt_api_key:  # WormGPT result
                    analysis_result["wormgpt_results"] = result
        
        # Combine results from both AIs
        if analysis_result["deepseek_results"] and analysis_result["wormgpt_results"]:
            analysis_result["combined_insights"] = self._combine_ai_results(
                analysis_result["deepseek_results"], 
                analysis_result["wormgpt_results"]
            )
            analysis_result["overall_confidence"] = (
                analysis_result["deepseek_results"].get("confidence", 0.5) + 
                analysis_result["wormgpt_results"].get("confidence", 0.5)
            ) / 2
        elif analysis_result["deepseek_results"]:
            analysis_result["overall_confidence"] = analysis_result["deepseek_results"].get("confidence", 0.5)
        elif analysis_result["wormgpt_results"]:
            analysis_result["overall_confidence"] = analysis_result["wormgpt_results"].get("confidence", 0.5)
        
        # Extract vulnerabilities and recommendations
        all_vulns = []
        all_recs = []
        
        if analysis_result["deepseek_results"].get("vulnerabilities"):
            all_vulns.extend(analysis_result["deepseek_results"]["vulnerabilities"])
        if analysis_result["wormgpt_results"].get("vulnerabilities"):
            all_vulns.extend(analysis_result["wormgpt_results"]["vulnerabilities"])
        if analysis_result["deepseek_results"].get("recommendations"):
            all_recs.extend(analysis_result["deepseek_results"]["recommendations"])
        if analysis_result["wormgpt_results"].get("recommendations"):
            all_recs.extend(analysis_result["wormgpt_results"]["recommendations"])
        
        analysis_result["vulnerabilities_found"] = list(set(all_vulns))  # Remove duplicates
        analysis_result["recommended_fixes"] = list(set(all_recs))
        
        analysis_result["processing_time"] = time.time() - start_time
        
        logger.info(f"🤖 Dual AI analysis completed in {analysis_result['processing_time']:.2f}s")
        return analysis_result
    
    async def _analyze_with_deepseek(self, apk_info: str, category: str) -> Dict[str, Any]:
        """Analyze with DeepSeek AI"""
        if not self.deepseek_api_key:
            return {"success": False, "error": "DeepSeek API key not configured"}
        
        try:
            headers = {
                "Authorization": f"Bearer {self.deepseek_api_key}",
                "Content-Type": "application/json"
            }
            
            prompt = f"""
You are an expert Android security analyst. Analyze this APK for vulnerabilities and cracking opportunities:

APK Info: {apk_info}
Category: {category}

Provide detailed analysis with:
- List of vulnerabilities found
- Security bypass methods
- Recommended modifications  
- Crack patterns to implement
- Code locations for changes
- Confidence level (0.0-1.0)
- Risk assessment (LOW/MEDIUM/HIGH)

Return in JSON format:
{{
    "vulnerabilities": [
        {{"type": "vuln_type", "location": "location", "severity": "HIGH/MEDIUM/LOW", "description": "..."}}
    ],
    "recommendations": ["list", "of", "recommendations"],
    "confidence": 0.85,
    "risk_assessment": "MEDIUM"
}}
"""
            
            payload = {
                "model": "deepseek-chat",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.3,
                "max_tokens": 2048
            }
            
            async with self.session.post(self.deepseek_url, json=payload, headers=headers) as response:
                if response.status == 200:
                    result = await response.json()
                    ai_response = result["choices"][0]["message"]["content"]
                    
                    try:
                        analysis = json.loads(ai_response)
                        analysis["success"] = True
                        return analysis
                    except json.JSONDecodeError:
                        # If not JSON, return parsed data
                        return {
                            "success": True,
                            "raw_response": ai_response,
                            "vulnerabilities": [],
                            "recommendations": [],
                            "confidence": 0.6
                        }
                else:
                    error_text = await response.text()
                    return {
                        "success": False,
                        "error": f"DeepSeek API error {response.status}: {error_text}",
                        "confidence": 0.0
                    }
        
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "confidence": 0.0
            }
    
    async def _analyze_with_wormgpt(self, apk_info: str, category: str) -> Dict[str, Any]:
        """Analyze with WormGPT AI"""
        if not self.wormgpt_api_key:
            return {"success": False, "error": "WormGPT API key not configured"}
        
        try:
            headers = {
                "Authorization": f"Bearer {self.wormgpt_api_key}",
                "Content-Type": "application/json"
            }
            
            # WormGPT has conversation ID support
            payload = {
                "text": f"Analyze this APK for {category} cracking: {apk_info}. Find specific crack patterns, bypass methods, and exploitation vectors. Return structured analysis with vulnerabilities, methods, and code modification suggestions.",
                "model": "wormgpt-v2"
            }
            
            async with self.session.post(self.wormgpt_url, json=payload, headers=headers) as response:
                if response.status == 200:
                    result = await response.json()
                    
                    if result.get("status") == "success":
                        response_text = result.get("reply", result.get("response", str(result)))
                        
                        # Parse WormGPT response
                        return {
                            "success": True,
                            "response": response_text,
                            "chat_id": result.get("chat_id"),
                            "vulnerabilities": self._extract_wormgpt_vulnerabilities(response_text),
                            "recommendations": self._extract_wormgpt_recommendations(response_text),
                            "confidence": 0.75  # WormGPT confidence
                        }
                    else:
                        error_msg = result.get("error", result.get("message", "Unknown error"))
                        return {
                            "success": False,
                            "error": f"WormGPT API error: {error_msg}",
                            "confidence": 0.0
                        }
                else:
                    error_text = await response.text()
                    return {
                        "success": False,
                        "error": f"WormGPT API error {response.status}: {error_text}",
                        "confidence": 0.0
                    }
        
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "confidence": 0.0
            }

    def _combine_ai_results(self, ds_result: Dict, wg_result: Dict) -> Dict[str, Any]:
        """Combine results from both AIs"""
        combined = {
            "total_vulnerabilities": 0,
            "combined_vulnerabilities": [],
            "combined_recommendations": [],
            "ai_consistency_score": 0.0,
            "confidence_score": 0.0,
            "consensus_level": "low"
        }

        # Combine vulnerabilities
        ds_vulns = ds_result.get("vulnerabilities", [])
        wg_vulns = wg_result.get("vulnerabilities", [])

        all_vulns = ds_vulns + wg_vulns
        unique_vulns = {}
        for vuln in all_vulns:
            key = f"{vuln.get('type', '')}-{vuln.get('location', '')}"
            if key not in unique_vulns:
                unique_vulns[key] = vuln

        combined["combined_vulnerabilities"] = list(unique_vulns.values())
        combined["total_vulnerabilities"] = len(unique_vulns)

        # Combine recommendations
        ds_recs = ds_result.get("recommendations", [])
        wg_recs = wg_result.get("recommendations", [])

        combined["combined_recommendations"] = list(set(ds_recs + wg_recs))

        # Calculate combined confidence score
        ds_conf = ds_result.get("confidence", 0.5)
        wg_conf = wg_result.get("confidence", 0.5)
        combined["confidence_score"] = (ds_conf + wg_conf) / 2

        # Calculate AI consistency
        common_vuln_types = set()
        for ds_vuln in ds_vulns:
            for wg_vuln in wg_vulns:
                if ds_vuln.get("type") == wg_vuln.get("type"):
                    common_vuln_types.add(ds_vuln.get("type"))

        total_vuln_types = len(set(v.get("type") for v in ds_vulns + wg_vulns))
        if total_vuln_types > 0:
            combined["ai_consistency_score"] = len(common_vuln_types) / total_vuln_types
        else:
            combined["ai_consistency_score"] = 1.0

        # Determine consensus level
        if combined["ai_consistency_score"] >= 0.8:
            combined["consensus_level"] = "high"
        elif combined["ai_consistency_score"] >= 0.5:
            combined["consensus_level"] = "medium"
        else:
            combined["consensus_level"] = "low"

        return combined

# Global instance
ai_analyzer = AIAnalyzer()
    
    def _combine_ai_results(self, ds_result: Dict, wg_result: Dict) -> Dict[str, Any]:
        """Combine results from both AIs"""
        combined = {
            "total_vulnerabilities": 0,
            "security_patterns_found": [],
            "recommended_methods": [],
            "consistency_score": 0.0,
            "conflict_count": 0
        }
        
        # Combine vulnerabilities
        all_vulns = []
        all_vulns.extend(ds_result.get("vulnerabilities", []))
        all_vulns.extend(wg_result.get("vulnerabilities", []))
        
        # Remove duplicates and calculate count
        unique_vulns = {}
        for vuln in all_vulns:
            key = f"{vuln.get('type', '')}-{vuln.get('location', '')}"
            if key not in unique_vulns:
                unique_vulns[key] = vuln
        
        combined["total_vulnerabilities"] = len(unique_vulns)
        combined["vulnerabilities"] = list(unique_vulns.values())[:15]  # Limit to 15
        
        # Combine recommendations  
        all_recs = []
        all_recs.extend(ds_result.get("recommendations", []))
        all_recs.extend(wg_result.get("recommendations", []))
        combined["recommended_methods"] = list(set(all_recs))
        
        # Calculate consistency between AIs
        if ds_result.get("success") and wg_result.get("success"):
            # Simple consistency check based on overlap of findings
            ds_vuln_types = {v.get('type') for v in ds_result.get("vulnerabilities", [])}
            wg_vuln_types = {v.get('type') for v in wg_result.get("vulnerabilities", [])}
            
            common_vulns = ds_vuln_types & wg_vuln_types
            total_vulns = len(ds_vuln_types | wg_vuln_types)
            
            if total_vulns > 0:
                combined["consistency_score"] = len(common_vulns) / total_vulns
            else:
                combined["consistency_score"] = 1.0  # Both found nothing, consistent
            
            combined["conflict_count"] = len(ds_vuln_types) + len(wg_vuln_types) - len(common_vulns)
        
        return combined

# Global instance
ai_analyzer = AIAnalyzer()