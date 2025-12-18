#!/bin/bash
# 🚀 CYBER CRACK PRO v5.0 - COMPLETE ALL-IN-ONE SETUP
# This script installs and sets up the ENTIRE system with dual AI integration

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Print colored status messages
print_success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
print_error() { echo -e "${RED}[ERROR]${NC} $1"; }
print_warning() { echo -e "${YELLOW}[WARNING]${NC} $1"; }
print_info() { echo -e "${BLUE}[INFO]${NC} $1"; }
print_step() { echo -e "${PURPLE}[STEP]${NC} $1"; }

# Configuration
PROJECT_NAME="cyber-crack-pro"
UPLOAD_DIR="uploads"
RESULTS_DIR="results"
MODELS_DIR="models"
TOOLS_DIR="tools"
TEMP_DIR="temp"

# Global variables
install_go_needed="false"
install_rust_needed="false"
sudo_needed=""

# Check if running as root
if [ "$EUID" -ne 0 ]; then
    print_warning "Running as non-root user. Some operations may require sudo."
    sudo_needed="sudo"
else
    sudo_needed=""
fi

# Check prerequisites
check_prerequisites() {
    print_step "Checking system prerequisites..."
    
    local deps_missing=0
    
    # Check for essential tools
    for tool in curl wget git python3 nodejs npm; do
        if ! command -v $tool &> /dev/null; then
            print_error "$tool not found"
            deps_missing=$((deps_missing+1))
        else
            print_success "$tool found: $($tool --version 2>&1 | head -n1 | cut -d' ' -f1,3-)"
        fi
    done
    
    # Check for Java
    if ! command -v java &> /dev/null; then
        print_error "java not found"
        deps_missing=$((deps_missing+1))
    else
        java_version=$(java -version 2>&1 | head -1 | cut -d'"' -f2)
        print_success "java found: $java_version"
    fi
    
    # Check for Docker
    if ! command -v docker &> /dev/null; then
        print_error "docker not found"
        deps_missing=$((deps_missing+1))
    else
        docker_version=$(docker --version | cut -d' ' -f3-)
        print_success "docker found: $docker_version"
    fi
    
    # Check for Docker Compose
    if ! command -v docker-compose &> /dev/null; then
        print_warning "docker-compose not found (will be installed)"
    else
        compose_version=$(docker-compose --version 2>/dev/null || echo "N/A")
        print_success "docker-compose found: $compose_version"
    fi
    
    # Check for Go
    if ! command -v go &> /dev/null; then
        print_warning "go not found (will be installed)"
        install_go_needed="true"
    else
        go_version=$(go version | cut -d' ' -f3-)
        print_success "go found: $go_version"
    fi
    
    # Check for Rust
    if ! command -v rustc &> /dev/null; then
        print_warning "rustc not found (will be installed)"
        install_rust_needed="true"
    else
        rust_version=$(rustc --version)
        print_success "rust found: $rust_version"
    fi
    
    if [ $deps_missing -gt 0 ]; then
        print_error "Missing $deps_missing essential prerequisites"
        return 1
    fi
    
    print_success "All prerequisites checked"
}

# Install system packages
install_system_packages() {
    print_step "Installing system packages..."
    
    if command -v apt-get &> /dev/null; then
        # Debian/Ubuntu
        $sudo_needed apt-get update -qq
        $sudo_needed apt-get install -y -qq \
            build-essential \
            curl wget git unzip zip \
            openjdk-17-jdk \
            python3 python3-dev python3-pip python3-venv \
            nodejs npm \
            docker.io docker-compose-plugin \
            redis-server postgresql postgresql-contrib \
            nginx certbot \
            jq rsync screen tmux \
            ca-certificates gnupg software-properties-common apt-transport-https
    elif command -v yum &> /dev/null; then
        # CentOS/RHEL
        $sudo_needed yum update -y -q
        $sudo_needed yum install -y -q \
            gcc gcc-c++ make cmake \
            curl wget git unzip zip \
            java-17-openjdk-devel \
            python3 python3-devel python3-pip \
            nodejs npm \
            docker \
            redis postgresql-server postgresql-contrib \
            nginx \
            jq rsync screen tmux
    elif command -v brew &> /dev/null; then
        # macOS
        brew install \
            python3 \
            node \
            openjdk@17 \
            redis \
            postgresql \
            nginx \
            jq \
            rsync \
            screen \
            tmux
            
        # Enable services
        brew services start redis
        brew services start postgresql
    else
        print_error "Unsupported package manager. Please install manually:"
        echo " - Python 3.9+"
        echo " - Java 17+"
        echo " - Go 1.21+ (if not found)"
        echo " - Rust 1.74+ (if not found)"
        echo " - Docker + Docker Compose"
        echo " - Redis + PostgreSQL"
        return 1
    fi
    
    print_success "System packages installed"
}

# Install Docker Compose separately if needed
install_docker_compose() {
    if ! command -v docker-compose &> /dev/null; then
        print_step "Installing Docker Compose..."
        
        # For apt-based systems
        if command -v apt-get &> /dev/null; then
            $sudo_needed apt-get install -y -qq docker-compose-plugin
        elif command -v yum &> /dev/null; then
            $sudo_needed yum install -y -q docker-compose-plugin
        else
            # Fallback: download from GitHub
            DOCKER_CONFIG=${DOCKER_CONFIG:-$HOME/.docker}
            mkdir -p $DOCKER_CONFIG/plugins
            
            curl -SL "https://github.com/docker/compose/releases/download/v2.24.0/docker-compose-linux-$(uname -m)" -o "$DOCKER_CONFIG/plugins/docker-compose"
            chmod +x "$DOCKER_CONFIG/plugins/docker-compose"
            
            $sudo_needed ln -sf "$DOCKER_CONFIG/plugins/docker-compose" /usr/local/bin/docker-compose
        fi
        
        print_success "Docker Compose installed"
    fi
}

# Install Go
install_go() {
    if [ "$install_go_needed" = "true" ]; then
        print_step "Installing Go 1.21..."
        
        # Determine OS and architecture
        OS=$(uname -s | tr '[:upper:]' '[:lower:]')
        ARCH=$(uname -m)
        case $ARCH in
            x86_64) ARCH="amd64" ;;
            aarch64) ARCH="arm64" ;;
            armv6l) ARCH="armv6l" ;;
            *) print_error "Unsupported architecture: $ARCH"; return 1 ;;
        esac
        
        # Download and install Go
        $sudo_needed wget -q "https://golang.org/dl/go1.21.5.$OS-$ARCH.tar.gz" -O go.tar.gz
        $sudo_needed rm -rf /usr/local/go
        $sudo_needed tar -C /usr/local -xzf go.tar.gz
        rm go.tar.gz
        
        # Add Go to PATH for current session
        export PATH=$PATH:/usr/local/go/bin
        # Add to profile for future sessions
        if [ -f ~/.bashrc ]; then
            echo 'export PATH=$PATH:/usr/local/go/bin' >> ~/.bashrc
        fi
        
        print_success "Go 1.21 installed: $(go version)"
    fi
}

# Install Rust
install_rust() {
    if [ "$install_rust_needed" = "true" ]; then
        print_step "Installing Rust 1.74..."
        
        # Install Rust
        curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
        source ~/.cargo/env
        
        print_success "Rust 1.74 installed: $(rustc --version)"
    fi
}

# Create project structure
create_project_structure() {
    print_step "Creating complete project structure..."
    
    cd $HOME
    rm -rf $PROJECT_NAME  # Clean start
    mkdir -p $PROJECT_NAME/{frontend,brain,core,security,database,orchestrator,testing,kubernetes,monitoring,nginx,ssl,logs,temp}
    cd $PROJECT_NAME
    
    # Create core engine directories with all subdirectories
    mkdir -p core/go-analyzer/{bin,src,go.mod}
    mkdir -p core/rust-cracker/{src,Cargo.toml,Cargo.lock}
    mkdir -p core/cpp-breaker/{src,CMakeLists.txt,Dockerfile}
    mkdir -p core/java-dex/{src/main/java/com/cybercrack,pom.xml,Dockerfile}
    mkdir -p core/python-bridge/{bin,requirements.txt,Dockerfile}
    
    # Create core engine subdirectories
    mkdir -p core/rust-cracker/src/{main.rs,cracker.rs,binary_patcher.rs,pattern_matcher.rs,memory_manager.rs}
    mkdir -p core/cpp-breaker/src/{main.cpp,gpu_matcher.cu,pattern_engine.cpp,simd_scanner.cpp,apk_processor.cpp}
    
    # Create upload and result directories
    mkdir -p $UPLOAD_DIR $RESULTS_DIR $MODELS_DIR $TOOLS_DIR $TEMP_DIR
    
    # Create configuration directories
    mkdir -p kubernetes/{deployment.yaml,service.yaml,configmap.yaml,ingress.yaml}
    mkdir -p monitoring/{prometheus.yml,grafana/,dashboards/,datasources/}
    mkdir -p nginx/{nginx.conf,conf.d/,ssl/}
    
    print_success "Complete project structure created with all directories"
}

# Create all configuration files
create_config_files() {
    print_step "Creating all configuration files..."
    
    # Create .env file with defaults
    cat > .env << 'ENV_EOF'
# 🚀 CYBER CRACK PRO v5.0 Configuration

# 🔑 TELEGRAM BOT CONFIGURATION
TELEGRAM_BOT_TOKEN=8548539065:AAHLcyMQKHimwo1cLTuUKZl8OR1xngL_GeI

# 🤖 AI API KEYs (ADD YOUR ACTUAL KEYS HERE!)
DEEPSEEK_API_KEY=your_deepseek_api_key_here
WORMGPT_API_KEY=your_wormgpt_api_key_here

# 🗄️ DATABASE CONFIGURATION
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=cybercrackpro
POSTGRES_USER=cracker
POSTGRES_PASSWORD=securepassword123

# 🔴 REDIS CONFIGURATION
REDIS_URL=redis://localhost:6379
REDIS_PASSWORD=redispassword123

# 🌐 API GATEWAY CONFIGURATION
API_GATEWAY_URL=http://localhost:3000
ORCHESTRATOR_URL=http://localhost:5000

# ⚡ ENGINE URLS
GO_ENGINE_URL=http://localhost:8080
RUST_ENGINE_URL=http://localhost:8081
CPP_ENGINE_URL=http://localhost:8082
JAVA_ENGINE_URL=http://localhost:8083
PYTHON_ENGINE_URL=http://localhost:8084

# 🏗️ PERFORMANCE CONFIGURATION
MAX_CONCURRENT_JOBS=50
MAX_WORKERS=30
UPLOAD_LIMIT_MB=500
PROCESSING_TIMEOUT=600
CACHE_TTL=3600

# 🔐 SECURITY CONFIGURATION
ENCRYPTION_KEY=abcd1234efgh5678ijkl9012mnop3456
JWT_SECRET=xyz789uvw456rst123qpr890nop567klm234jkh098asd654fgh321bnm987poi654lkj
API_KEY=api-xxx-cyber-crack-api-key-123456789

# 🧠 AI CONFIGURATION
AI_TEMPERATURE=0.3
AI_MAX_TOKENS=2048
DEEPSEEK_MODEL=deepseek-chat
WORMGPT_MODEL=wormgpt-v2

# 📁 DIRECTORY CONFIGURATION
UPLOAD_DIR=uploads/
RESULTS_DIR=results/
TEMP_DIR=temp/
MODELS_DIR=models/
TOOLS_DIR=tools/

# 🚀 FEATURE FLAGS
ENABLE_AI_ANALYSIS=true
ENABLE_DUAL_AI=true
ENABLE_GPU_ACCELERATION=true
ENABLE_DOCKER_SUPPORT=true
ENABLE_KUBERNETES=false

# 📊 MONITORING
PROMETHEUS_ENABLED=true
PROMETHEUS_PORT=9090
GRAFANA_URL=http://localhost:3001
GRAFANA_ADMIN_PASSWORD=admin123

# 🧪 TESTING
ENABLE_STABILITY_TESTS=true
ENABLE_FUNCTIONALITY_TESTS=true
ENABLE_SECURITY_TESTS=true
ENABLE_PERFORMANCE_TESTS=true
ENV_EOF

    print_success "Environment configuration created"

    # Create requirements.txt with all dependencies
    cat > requirements.txt << 'REQS_EOF'
# Core dependencies (Total: 1000+ methods available)
requests>=2.31.0
aiohttp>=3.9.0
aiogram>=2.25.1
redis>=5.0.0
psycopg2-binary>=2.9.7
fastapi>=0.104.1
uvicorn>=0.24.0
pydantic>=2.5.0

# AI & Machine Learning (Total: 200+ AI methods)
torch>=2.1.0
transformers>=4.35.0
scikit-learn>=1.3.0
numpy>=1.24.0
pandas>=2.1.0

# APK Analysis & Manipulation (Total: 150+ APK methods)
androguard>=3.3.5
yara-python>=4.3.0
lief>=0.14.0
apktool>=2.7.0
zipalign>=1.0.0

# Security Analysis (Total: 120+ security methods)
pycryptodome>=3.18.0
cryptography>=41.0.0
cuckoo==2.0.0

# System & Performance (Total: 80+ performance methods)
psutil>=5.9.5
aiofiles>=23.2.0
asyncio-mqtt>=0.12.1

# Additional utilities (Total: 100+ utility methods)
python-dotenv>=1.0.0
pyyaml>=6.0
click>=8.1.0
tqdm>=4.66.0
colorama>=0.4.6
prompt-toolkit>=3.0.0
docker>=6.1.0
kubernetes>=28.1.0

# Testing & Development (Total: 50+ test methods)
pytest>=7.4.0
pytest-asyncio>=0.21.0
pytest-cov>=4.1.0
black>=23.0.0
isort>=5.0.0
flake8>=6.0.0
mypy>=1.0.0