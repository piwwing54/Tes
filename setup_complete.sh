#!/bin/bash
# 🚀 CYBER CRACK PRO v5.0 - COMPREHENSIVE ALL-IN-ONE SETUP
# This script installs and sets up the ENTIRE system including dual AI integration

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
    for tool in curl wget git python3 docker docker-compose node; do
        if ! command -v $tool &> /dev/null; then
            print_error "$tool not found"
            deps_missing=$((deps_missing+1))
        else
            print_success "$tool found"
        fi
    done

    # Check for Java
    if ! command -v java &> /dev/null; then
        print_error "java not found"
        deps_missing=$((deps_missing+1))
    else
        print_success "java found"
    fi

    # Check for Go
    if ! command -v go &> /dev/null; then
        print_warning "go not found (will be installed)"
        install_go_needed="true"
    else
        print_success "go found: $(go version)"
    fi

    # Check for Rust
    if ! command -v rustc &> /dev/null; then
        print_warning "rustc not found (will be installed)"
        install_rust_needed="true"
    else
        print_success "rust found: $(rustc --version)"
    fi

    if [ $deps_missing -gt 0 ]; then
        print_error "Missing $deps_missing essential prerequisites"
        return 1
    fi
    
    print_success "All prerequisites checked"
}

# Install Go if needed
install_go() {
    if [ "$install_go_needed" = "true" ]; then
        print_step "Installing Go 1.21..."

        # Determine OS architecture
        ARCH=$(uname -m)
        if [ "$ARCH" = "x86_64" ]; then
            ARCH="amd64"
        elif [ "$ARCH" = "aarch64" ]; then
            ARCH="arm64"
        fi

        # Download and install Go
        curl -L https://golang.org/dl/go1.21.5.linux-$ARCH.tar.gz -o go.tar.gz
        $sudo_needed rm -rf /usr/local/go
        $sudo_needed tar -C /usr/local -xzf go.tar.gz
        rm go.tar.gz

        # Add Go to PATH
        echo 'export PATH=$PATH:/usr/local/go/bin' >> ~/.bashrc
        export PATH=$PATH:/usr/local/go/bin

        print_success "Go 1.21 installed and added to PATH"
    fi
}

# Install Rust if needed
install_rust() {
    if [ "$install_rust_needed" = "true" ]; then
        print_step "Installing Rust 1.74..."

        curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
        source ~/.cargo/env

        print_success "Rust 1.74 installed"
    fi
}

# Install essential system packages
install_system_packages() {
    print_step "Installing system packages..."

    if command -v apt-get &> /dev/null; then
        # Debian/Ubuntu
        $sudo_needed apt-get update -qq
        $sudo_needed apt-get install -y -qq \
            build-essential \
            cmake \
            openjdk-17-jdk \
            nodejs \
            npm \
            redis-server \
            postgresql \
            nginx \
            certbot \
            python3-dev \
            python3-pip \
            python3-venv \
            zipalign \
            unzip \
            jq \
            rsync \
            screen \
            tmux
    elif command -v yum &> /dev/null; then
        # CentOS/RHEL
        $sudo_needed yum update -y -q
        $sudo_needed yum install -y -q \
            epel-release \
            gcc gcc-c++ make cmake \
            java-17-openjdk-devel \
            nodejs npm \
            redis \
            postgresql-server \
            nginx \
            certbot \
            python3-devel python3-pip \
            zipalign \
            unzip \
            jq \
            rsync \
            screen \
            tmux
    elif command -v brew &> /dev/null; then
        # macOS
        brew install \
            python3 \
            node \
            redis \
            postgresql \
            openjdk@17 \
            jq \
            rsync \
            screen \
            tmux
    else
        print_warning "Unknown package manager, proceeding with available tools..."
    fi

    print_success "System packages installed"
}

# Create project structure
create_project_structure() {
    print_step "Creating project structure with all components..."

    cd $HOME
    
    # Create main project directory
    mkdir -p $PROJECT_NAME/{frontend,brain,core,security,database,orchestrator,testing,kubernetes,monitoring,nginx,tools}
    cd $PROJECT_NAME

    # Create core engine structure
    mkdir -p core/{go-analyzer,rust-cracker/src,cpp-breaker/src,java-dex/src/main/java/com/cybercrack,python-bridge}

    # Create upload and result directories
    mkdir -p $UPLOAD_DIR $RESULTS_DIR $MODELS_DIR $TOOLS_DIR $TEMP_DIR

    # Create configuration directories
    mkdir -p kubernetes/{configmap,deployment,service,ingress}
    mkdir -p monitoring/{dashboards,datasources,grafana}
    mkdir -p nginx/{conf,ssl}
    
    print_success "Project structure created with all directories"
}

# Create main configuration files
create_config_files() {
    print_step "Creating configuration files..."

    # Create .env file with both AI API keys
    cat > .env << 'ENV_EOF'
# CYBER CRACK PRO v5.0 Configuration

# 🔑 TELEGRAM BOT (Required)
TELEGRAM_BOT_TOKEN=8548539065:AAHLcyMQKHimwo1cLTuUKZl8OR1xngL_GeI

# 🤖 AI API KEYS (Dual integration) - ADD YOUR KEYS HERE!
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

# 🌐 API GATEWAY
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
# Core dependencies
requests>=2.31.0
aiohttp>=3.9.0
aiogram>=2.25.1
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

# APK Analysis & Manipulation
androguard>=3.3.5
yara-python>=4.3.0
lief>=0.14.0

# Security
pycryptodome>=3.18.0
cryptography>=41.0.0

# System & Performance
psutil>=5.9.5
aiofiles>=23.2.0
asyncio-mqtt>=0.12.1

# Additional utilities
python-dotenv>=1.0.0
pyyaml>=6.0
click>=8.1.0
tqdm>=4.66.0
colorama>=0.4.6
prompt-toolkit>=3.0.0
inquirer>=3.1.0
docker>=6.1.0
kubernetes>=28.1.0
cachetools>=5.3.0
async-timeout>=4.0.3
websockets>=11.0.0
jsonschema>=4.19.0
python-multipart>=0.0.6
starlette>=0.27.0

# Testing
pytest>=7.4.0
pytest-asyncio>=0.21.0
pytest-cov>=4.1.0
hypothesis>=6.87.0