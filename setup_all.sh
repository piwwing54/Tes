#!/bin/bash
# 🚀 CYBER CRACK PRO v5.0 - COMPREHENSIVE SETUP SCRIPT
# All-in-one setup for complete system including dual AI, all engines, and full deployment

set -e  # Exit on any error

echo "🚀 CYBER CRACK PRO v5.0 - COMPREHENSIVE SETUP"
echo "============================================="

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
PROJECT_DIR="cyber-crack-pro"
UPLOAD_DIR="uploads"
RESULTS_DIR="results"
MODELS_DIR="models"
TOOLS_DIR="tools"
TEMP_DIR="temp"

# Prerequisites check
print_step "Checking system prerequisites..."

if [ "$EUID" -ne 0 ]; then
    print_warning "Running as non-root user. Some operations may require sudo."
fi

# Install system dependencies
install_system_deps() {
    print_step "Installing system dependencies..."
    
    if command -v apt-get >/dev/null 2>&1; then
        # Ubuntu/Debian
        apt-get update -qq
        apt-get install -y -qq \
            curl wget git unzip zip \
            build-essential cmake \
            python3 python3-pip python3-venv \
            openjdk-17-jdk \
            nodejs npm \
            docker.io docker-compose \
            redis-server postgresql \
            nginx certbot \
            ca-certificates gnupg \
            software-properties-common apt-transport-https \
            openssh-server screen tmux
        
        print_success "System dependencies installed (Ubuntu/Debian)"
        
    elif command -v yum >/dev/null 2>&1; then
        # CentOS/RHEL/Fedora
        yum install -y -q \
            epel-release \
            curl wget git unzip zip \
            gcc gcc-c++ make cmake \
            python3 python3-pip \
            java-17-openjdk-devel \
            nodejs npm \
            docker \
            redis postgresql-server \
            nginx certbot \
            openssh-server screen tmux
        
        print_success "System dependencies installed (CentOS/RHEL)"
        
    elif command -v brew >/dev/null 2>&1; then
        # macOS
        brew install \
            python3 \
            node \
            redis \
            postgresql \
            wget \
            curl \
            git \
            openjdk@17 \
            docker-compose \
            nginx
        
        print_success "System dependencies installed (macOS)"
    else
        print_error "Unsupported OS. Please install dependencies manually."
        exit 1
    fi
}

# Install Go
install_go() {
    print_step "Installing Go 1.21..."
    
    if command -v go >/dev/null 2>&1; then
        print_info "Go already installed: $(go version)"
        return
    fi
    
    # Download Go
    wget -q https://golang.org/dl/go1.21.5.linux-amd64.tar.gz
    tar -C /usr/local -xzf go1.21.5.linux-amd64.tar.gz
    rm go1.21.5.linux-amd64.tar.gz
    
    # Add to PATH
    echo 'export PATH=$PATH:/usr/local/go/bin' >> ~/.bashrc
    export PATH=$PATH:/usr/local/go/bin
    
    print_success "Go 1.21 installed"
}

# Install Rust
install_rust() {
    print_step "Installing Rust 1.74..."
    
    if command -v rustc >/dev/null 2>&1; then
        print_info "Rust already installed: $(rustc --version)"
        return
    fi
    
    curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
    source ~/.cargo/env
    rustup update
    
    print_success "Rust 1.74 installed"
}

# Install Docker and Docker Compose
install_docker() {
    print_step "Installing Docker..."

    if ! command -v docker >/dev/null 2>&1; then
        # Install Docker
        curl -fsSL https://get.docker.com -o get-docker.sh
        sh get-docker.sh
        rm get-docker.sh
    fi
    
    if ! command -v docker-compose >/dev/null 2>&1; then
        # Install Docker Compose v2
        DOCKER_CONFIG=${DOCKER_CONFIG:-$HOME/.docker}
        mkdir -p $DOCKER_CONFIG/plugins
        curl -SL https://github.com/docker/compose/releases/download/v2.24.0/docker-compose-linux-x86_64 -o $DOCKER_CONFIG/plugins/docker-compose
        chmod +x $DOCKER_CONFIG/plugins/docker-compose
        
        # Add to PATH if needed
        if ! command -v docker-compose >/dev/null 2>&1; then
            ln -s $DOCKER_CONFIG/plugins/docker-compose /usr/local/bin/docker-compose
        fi
    fi
    
    # Start Docker service
    systemctl enable docker
    systemctl start docker
    
    print_success "Docker and Docker Compose installed"
}

# Create project structure
create_project_structure() {
    print_step "Creating project structure..."
    
    # Create main project directory
    mkdir -p $PROJECT_DIR
    cd $PROJECT_DIR
    
    # Create all required directories
    mkdir -p frontend/{static,templates}
    mkdir -p brain
    mkdir -p core/{go-analyzer,rust-cracker/cpp-breaker,java-dex/src/main/java/com/cybercrack,python-bridge}
    mkdir -p security
    mkdir -p database
    mkdir -p orchestrator
    mkdir -p testing
    mkdir -p kubernetes
    mkdir -p monitoring/{dashboards,datasources,grafana}
    mkdir -p nginx
    mkdir -p $UPLOAD_DIR $RESULTS_DIR $MODELS_DIR $TOOLS_DIR $TEMP_DIR
    
    # Create Go analyzer structure
    mkdir -p core/go-analyzer/{bin,src}
    
    # Create Rust cracker structure  
    mkdir -p core/rust-cracker/{src,target}
    
    # Create C++ breaker structure
    mkdir -p core/cpp-breaker/{src,build,obj}
    
    # Create Java DEX structure
    mkdir -p core/java-dex/{src/main/java/com/cybercrack,src/main/resources,pom.xml,target}
    
    # Create Python bridge structure
    mkdir -p core/python-bridge/{bin,lib,models}
    
    print_success "Project structure created with $PROJECT_DIR/"
}

# Create all Python requirements
create_requirements() {
    print_step "Creating Python requirements..."
    
    cat > requirements.txt << 'REQS_EOF'
# Core dependencies
requests>=2.31.0
aiohttp>=3.9.0
aiofiles>=23.2.0
aiogram==2.25.1
python-dotenv>=1.0.0
redis>=5.0.0
psycopg2-binary>=2.9.7
fastapi>=0.104.1
uvicorn>=0.24.0
pydantic>=2.5.0

# Machine Learning & AI
torch>=2.1.0
transformers>=4.35.0
scikit-learn>=1.3.0
numpy>=1.24.0
pandas>=2.1.0

# APK Analysis & Manipulation
androguard>=3.3.5
apktool>=2.7.0
yara-python>=4.3.0
lief>=0.14.0

# Security & Cracking
keystone-engine>=0.9.0
capstone>=5.0.0
pycryptodome>=3.18.0

# Performance & Optimization
asyncio-mqtt>=0.12.1
ray>=2.7.0
multiprocessing>=3.0.0

# Development & Testing
pytest>=7.4.0
pytest-asyncio>=0.21.0
pytest-cov>=4.1.0
black>=23.0.0
isort>=5.0.0

# Additional utilities
pyyaml>=6.0
cryptography>=41.0.0
click>=8.1.0
tqdm>=4.66.0
colorama>=0.4.0
prompt-toolkit>=3.0.0
inquirer>=3.1.0
psutil>=5.9.5
aiofiles>=23.0.0
websockets>=11.0.0
jsonschema>=4.19.0
python-multipart>=0.0.6
starlette>=0.27.0
gunicorn>=21.0.0
uvloop>=0.18.0
aioconsole>=0.6.0
docker>=6.1.0
kubernetes>=28.1.0
cachetools>=5.3.0
async-timeout>=4.0.3
REQS_EOF
    
    print_success "Python requirements created"
}

# Create all Go modules
create_go_modules() {
    print_step "Creating Go modules..."
    
    cd core/go-analyzer
    
    cat > go.mod << 'GO_MOD_EOF'
module cyber-crack-go-analyzer

go 1.21

require (
    github.com/gin-gonic/gin v1.9.1
    github.com/go-redis/redis/v8 v8.11.5
    github.com/lib/pq v1.10.9
    github.com/golang-jwt/jwt/v4 v4.5.0
    github.com/docker/docker-ce-cli v20.10.21+incompatible
    golang.org/x/crypto v0.14.0
    golang.org/x/net v0.15.0
    golang.org/x/sys v0.13.0
    github.com/rs/zerolog v1.30.0
    github.com/redis/go-redis/v9 v9.0.5
)

replace (
    github.com/docker/docker-ce-cli => github.com/docker/cli v20.10.21+incompatible
)
GO_MOD_EOF
    
    cat > go.sum << 'GO_SUM_EOF'
github.com/bytedance/sonic v1.9.1 h1:jtZtGkW34n3DCJN864pBR2Oc8h/ZL6ry8JEk7+3Ygq0=
github.com/gin-contrib/sse v0.1.0 h1:Y/yl/+Yxz8Q5eaPJLC/4VpAvRD7GKJsZWSIkCWD3i08=
github.com/gin-gonic/gin v1.9.1 h1:hNYi/3Ga1OZnEgnq65THJCLBsGD5DU9T218N2xDGx6E=
github.com/go-playground/locales v0.14.1 h1:pw4rhIhPhwQcJZ6v/zyeBW59x65uWauNZHCxS02q4jE=
github.com/go-playground/universal-translator v0.18.1 h1:8PDv4RQc/zG2y/tL8Qb/7KxZbP857V3WpBBYmjvN8Ws=
github.com/go-playground/validator/v10 v10.14.0 h1:jkcv3nhZR9hC8MgRUZ2gY+o76GrqBBztuf10Lf0891k=
github.com/go-redis/redis/v8 v8.11.5 h1:AYY2QyjlE+U7YmF05fP+GkHN3ZBDhDGQvKbqNgZaHKE=
github.com/golang-jwt/jwt/v4 v4.5.0 h1:5rJ7vJUmV0Yi0T04N+nKxX/q+7VggaMZqDd8a7kq4Zg=
github.com/json-iterator/go v1.1.12 h1:z2MFpQs1zTP8b3tQAvk935hQ+wTFf+bWG6J4X71jNls=
github.com/lib/pq v1.10.9 h1:v5JFXH4U4OCgwB+k2yLpxBVPGx4vB8RTWh7YJe5AQ9g=
github.com/mattn/go-isatty v0.0.19 h1:M+4GkCaG+EY5qk8cdpM4qlR20JGZm412HTv4780=
github.com/modern-go/concurrent v0.0.0-20180306012644-bacd9c7ef1dd h1:6dfe2e944b00c5ef61d2f1423f8c3e60e828b44d=
github.com/modern-go/reflect2 v1.0.2 h1:9f412s+6oIET4r1b14Y6kCGGz4p463HyF3bRuNJ95bc=
github.com/ugorji/go/codec v1.2.11 h1:XFVaVQQdqkiQz0e86wF/rf421AW4AkP6aKLg7ao7N6Q=
github.com/gin-contrib/sse v0.1.0/go.mod h1:RHrZQHX+NqdIxaCu7wLozoFS8CeG2z70tReh0p76E3E=
github.com/gin-gonic/gin v1.9.1/go.mod h1:OG8JhQY1wYUw9fYKSxJ9q8Y8ZwjEo60pY6uZ6Po6838=
github.com/go-playground/locales v0.14.1/go.mod h1:J7JK4vY0aZ6hQY0K2Q7E6iVNuYFZwwvLkBqRPG2EJH4=
github.com/go-playground/universal-translator v0.18.1/go.mod h1:mVeBLXlJqb4S2l4na989Y3qY9zJ8d4n1EpH1BBhCBmQ=
github.com/go-playground/validator/v10 v10.14.0/go.mod h1:7s2PvJiwKHS8JhbII9HX5wgl0Y84l4ZwnRK58Bq9YgE=
github.com/go-redis/redis/v8 v8.11.5/go.mod h1:jxN6xLzM4f2385Z9cj8Lk9rLgwmP8GxXzz0t9Gb3J5o=
github.com/golang-jwt/jwt/v4 v4.5.0/go.mod h1:drP5zG4f6o9s9JQaJ7Xp2wG0MJ4xC6CmYJ22qxCq7R0=
gopkg.in/yaml.v3 v3.0.1 h1:fxVm/GzAzEWqLHuvctI91KS+k7wgmLLqRa2h539x4pE=
gopkg.in/yaml.v2 v2.4.0 h1:MmekSb8A7tq5qh4d+yUR6VWXGrV7N42UJ+oLpL6xA/M=
GO_SUM_EOF
    
    cd ../..
    print_success "Go modules created"
}

# Create all Rust Cargo files
create_rust_cargo() {
    print_step "Creating Rust Cargo files..."
    
    cd core/rust-cracker
    
    cat > Cargo.toml << 'CARGO_TOML_EOF'
[package]
name = "cyber-crack-rust-cracker"
version = "3.0.0"
edition = "2021"

[dependencies]
tokio = { version = "1.0", features = ["full"] }
serde = { version = "1.0", features = ["derive"] }
serde_json = "1.0"
redis = { version = "0.24", features = ["tokio-comp"] }
reqwest = { version = "0.11", features = ["json"] }
regex = "1.0"  
futures = "0.3"
lazy_static = "1.4"
bytes = "1.0"
async-trait = "0.1"
thiserror = "1.0"
anyhow = "1.0"
log = "0.4"
env_logger = "0.10"
pin-project = "1.0"
async-stream = "0.3"
paste = "1.0"

[profile.release]
opt-level = 3
lto = true
codegen-units = 1
panic = "abort"
strip = true

[profile.dev]
opt-level = 0
debug = true
overflow-checks = true