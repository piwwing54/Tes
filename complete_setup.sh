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
            print_success "$tool found"
        fi
    done
    
    # Check for Java
    if ! command -v java &> /dev/null; then
        print_error "java not found"
        deps_missing=$((deps_missing+1))
    else
        print_success "java found: $(java -version 2>&1 | head -1)"
    fi
    
    # Check for Docker
    if ! command -v docker &> /dev/null; then
        print_error "docker not found"
        deps_missing=$((deps_missing+1))
    else
        print_success "docker found: $(docker --version | cut -d' ' -f3-)"
    fi
    
    # Check for Docker Compose
    if ! command -v docker-compose &> /dev/null; then
        print_warning "docker-compose not found (will be installed)"
    else
        print_success "docker-compose found: $(docker-compose --version | cut -d' ' -f3-)"
    fi
    
    # Check for Go
    if ! command -v go &> /dev/null; then
        print_warning "go not found (will be installed)"
        install_go_needed="true"
    else
        print_success "go found: $(go version | cut -d' ' -f3)"
    fi
    
    # Check for Rust
    if ! command -v rustc &> /dev/null; then
        print_warning "rustc not found (will be installed)"
        install_rust_needed="true"
    else
        print_success "rust found: $(rustc --version | cut -d' ' -f2)"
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
            nginx certbot \
            jq rsync screen tmux
    elif command -v brew &> /dev/null; then
        # macOS
        brew install \
            python3 \
            node \
            openjdk@17 \
            docker \
            redis \
            postgresql \
            nginx \
            jq \
            rsync \
            screen \
            tmux
            
        # For Docker on macOS, needs manual installation
        print_info "Please install Docker Desktop for macOS manually"
    else
        print_error "Unsupported package manager. Please install manually:"
        echo " - Python 3.9+"
        echo " - Java 17+"
        echo " - Go 1.21+"
        echo " - Rust 1.74+" 
        echo " - Docker + Docker Compose"
        echo " - Redis + PostgreSQL"
        return 1
    fi
    
    print_success "System packages installed"
}

# Install Go if needed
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
        echo 'export PATH=$PATH:/usr/local/go/bin' >> ~/.bashrc
        
        print_success "Go 1.21 installed: $(go version)"
    fi
}

# Install Rust if needed
install_rust() {
    if [ "$install_rust_needed" = "true" ]; then
        print_step "Installing Rust 1.74..."
        
        # Install Rust
        curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
        source ~/.cargo/env
        
        print_success "Rust 1.74 installed: $(rustc --version)"
    fi
}

# Install Python dependencies
install_python_deps() {
    print_step "Installing Python dependencies..."
    
    python3 -m pip install --upgrade pip
    python3 -m pip install -r requirements.txt
    
    # Install additional development dependencies
    python3 -m pip install --upgrade \
        setuptools wheel build pytest pytest-asyncio asyncio \
        aioredis redis.asyncio aioconsole
    
    print_success "Python dependencies installed"
}

# Create project structure
create_project_structure() {
    print_step "Creating project structure with all components..."
    
    cd $HOME
    rm -rf $PROJECT_NAME  # Clean start
    mkdir -p $PROJECT_NAME/{frontend,brain,core,security,database,orchestrator,testing,kubernetes,monitoring,nginx}
    cd $PROJECT_NAME
    
    # Create core engine directories
    mkdir -p core/{go-analyzer,rust-cracker/cpp-breaker,java-dex,python-bridge}
    mkdir -p core/rust-cracker/src
    mkdir -p core/cpp-breaker/src
    mkdir -p core/java-dex/src/main/java/com/cybercrack
    
    # Create upload and result directories
    mkdir -p $UPLOAD_DIR $RESULTS_DIR $MODELS_DIR $TOOLS_DIR $TEMP_DIR
    
    # Create configuration directories
    mkdir -p kubernetes/{deployment,service,configmap,ingress}
    mkdir -p monitoring/{dashboards,datasources,grafana}
    mkdir -p nginx/conf
    
    print_success "Complete project structure created"
}

# Create all configuration files
create_config_files() {
    print_step "Creating all configuration files with dual AI integration..."
    
    # Create .env file
    cat > .env << 'ENV_EOF'
# 🚀 CYBER CRACK PRO v5.0 Configuration

# 🔑 TELEGRAM BOT CONFIGURATION (Required)
TELEGRAM_BOT_TOKEN=8548539065:AAHLcyMQKHimwo1cLTuUKZl8OR1xngL_GeI

# 🤖 AI API KEYS (Dual integration - ADD YOUR KEYs HERE!)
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
GO_ENGINE_URL=http://go-analyzer:8080
RUST_ENGINE_URL=http://rust-cracker:8081
CPP_ENGINE_URL=http://cpp-breaker:8082
JAVA_ENGINE_URL=http://java-dex:8083
PYTHON_ENGINE_URL=http://python-bridge:8084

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