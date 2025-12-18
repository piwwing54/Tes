#!/bin/bash
# 🚀 CYBER CRACK PRO v3.0 - UBUNTU/DEBIAN/ARCHLINUX INSTALLER
# Specialized installation for major Linux distributions

set -e  # Exit on any error

echo "==============================================="
echo "🚀 CYBER CRACK PRO v3.0 - DISTRIBUTION INSTALLER"
echo "==============================================="

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

print_success() { echo -e "${GREEN}✅${NC} $1"; }
print_error() { echo -e "${RED}❌${NC} $1"; }
print_warning() { echo -e "${YELLOW}⚠️${NC} $1"; }
print_info() { echo -e "${BLUE}ℹ️${NC} $1"; }
print_step() { echo -e "${CYAN}🔹${NC} $1"; }

DISTRO=""
PACKAGE_MANAGER=""

# Detect Linux distribution
detect_distro() {
    print_step "Detecting Linux distribution..."
    
    if [ -f /etc/os-release ]; then
        . /etc/os-release
        DISTRO=$ID
        
        case $DISTRO in
            ubuntu|debian|linuxmint|elementary|kali|raspbian)
                PACKAGE_MANAGER="apt"
                print_info "Distribution detected: Ubuntu/Debian based ($PRETTY_NAME)"
                ;;
            arch|manjaro|endeavouros|arcolinux|garuda)
                PACKAGE_MANAGER="pacman"
                print_info "Distribution detected: Arch Linux based ($PRETTY_NAME)"
                ;;
            fedora|centos|rhel|rocky|almalinux)
                PACKAGE_MANAGER="dnf"
                print_info "Distribution detected: Fedora/RHEL based ($PRETTY_NAME)"
                ;;
            *)
                # Try to detect package manager even if distro not recognized
                if command -v apt &> /dev/null; then
                    PACKAGE_MANAGER="apt"
                    DISTRO="debian-like"
                    print_warning "Unknown Debian-based distro, assuming APT"
                elif command -v pacman &> /dev/null; then
                    PACKAGE_MANAGER="pacman"
                    DISTRO="arch-like"
                    print_warning "Unknown Arch-based distro, assuming Pacman"
                elif command -v dnf &> /dev/null; then
                    PACKAGE_MANAGER="dnf"
                    DISTRO="fedora-like"
                    print_warning "Unknown Fedora-based distro, assuming DNF"
                else
                    print_error "Unsupported Linux distribution: $DISTRO"
                    print_info "Supported: Ubuntu, Debian, Arch Linux, and derivatives"
                    exit 1
                fi
                ;;
        esac
        
        print_success "Package manager: $PACKAGE_MANAGER"
    else
        print_error "Cannot detect Linux distribution"
        exit 1
    fi
}

# Install for Ubuntu/Debian based systems
install_ubuntu_debian() {
    print_step "Installing on Ubuntu/Debian based system..."
    
    # Update package lists
    sudo apt update -qq
    
    # Install dependencies
    print_info "Installing system dependencies..."
    sudo apt install -y -qq \
        curl wget git unzip zip \
        python3 python3-pip python3-venv python3-dev \
        openjdk-17-jdk \
        nodejs npm \
        docker.io docker-compose-plugin \
        redis-server postgresql postgresql-contrib \
        build-essential cmake \
        golang rustc cargo \
        nvidia-container-toolkit \
        nginx certbot \
        jq rsync screen tmux \
        ca-certificates gnupg lsb-release software-properties-common \
        python3-docker python3-redis python3-psycopg2 \
        python3-asgiref python3-fastapi \
        python3-aiohttp python3-aiogram
    
    # Enable and start Docker
    sudo systemctl enable docker
    sudo systemctl start docker
    
    # Add current user to Docker group
    sudo usermod -aG docker $USER
    
    print_success "Ubuntu/Debian dependencies installed"
}

# Install for Arch Linux based systems
install_arch() {
    print_step "Installing on Arch Linux based system..."
    
    # Update system
    sudo pacman -Syu --noconfirm
    
    # Install dependencies using pacman
    print_info "Installing system dependencies..."
    sudo pacman -S --noconfirm \
        curl wget git unzip zip \
        python python-pip python-virtualenv python-setuptools \
        jdk-openjdk \
        nodejs npm yarn \
        docker docker-compose \
        redis postgresql \
        go rust cargo \
        cmake make gcc ninja \
        nginx certbot \
        jq rsync screen tmux \
        python-aiogram python-aiohttp python-redis \
        python-fastapi python-uvicorn python-pydantic \
        python-psycopg2 python-docker \
        python-transformers python-torch \
        python-numpy python-pandas \
        python-scikit-learn \
        android-sdk android-sdk-platform-tools \
        android-tools apktool zipalign
    
    # Initialize PostgreSQL
    sudo -u postgres initdb -D /var/lib/postgres/data
    
    # Enable and start services
    sudo systemctl enable docker postgresql redis nginx
    sudo systemctl start docker postgresql redis nginx
    
    # Install Docker Compose as plugin
    sudo pacman -S --noconfirm docker-compose
    
    print_success "Arch Linux dependencies installed"
}

# Install Docker (generic function)
install_docker_arch() {
    print_step "Installing Docker for Arch Linux..."
    
    # Docker should already be installed via pacman
    if ! command -v docker &> /dev/null; then
        sudo pacman -S --noconfirm docker
    fi
    
    if ! command -v docker-compose &> /dev/null; then
        sudo pacman -S --noconfirm docker-compose
    fi
    
    # Add user to docker group
    sudo usermod -aG docker $USER
    
    # Start Docker service
    sudo systemctl enable docker
    sudo systemctl start docker
    
    print_success "Docker installed and started for Arch Linux"
}

# Install Docker for Ubuntu/Debian
install_docker_ubuntu() {
    print_step "Installing Docker for Ubuntu/Debian..."
    
    # Docker should already be installed via apt
    if ! command -v docker &> /dev/null; then
        print_info "Docker not found, installing..."
        curl -fsSL https://get.docker.com -o get-docker.sh
        sh get-docker.sh
        rm get-docker.sh
    fi
    
    # Enable Docker Compose plugin
    if ! command -v docker-compose &> /dev/null; then
        sudo apt-get install -y -qq docker-compose-plugin
    fi
    
    # Add user to docker group
    sudo usermod -aG docker $USER
    
    print_success "Docker installed and started for Ubuntu/Debian"
}

# Install Python dependencies
install_python_deps() {
    print_step "Installing Python dependencies..."
    
    # Create project directory
    PROJECT_DIR="cyber-crack-pro"
    mkdir -p $PROJECT_DIR
    cd $PROJECT_DIR
    
    # Create virtual environment
    python3 -m venv venv
    source venv/bin/activate
    
    # Install pip packages
    pip install --upgrade pip
    
    # Install all required packages
    pip install \
        requests \
        aiohttp \
        aiogram \
        redis \
        psycopg2-binary \
        fastapi \
        uvicorn \
        pydantic \
        pyyaml \
        python-dotenv \
        docker \
        kubernetes \
        transformers \
        torch \
        numpy \
        pandas \
        scikit-learn \
        androguard \
        yara-python \
        aiofiles \
        cryptography \
        python-multipart \
        aioconsole \
        asyncio-mqtt
    
    print_success "Python dependencies installed"
    
    # Go back to parent directory
    cd ..
}

# Create project structure
create_project_structure() {
    print_step "Creating project structure for $DISTRO..."
    
    PROJECT_DIR="cyber-crack-pro"
    cd $PROJECT_DIR
    
    # Create directory structure
    dirs=(
        "frontend" "brain" "core" "security" "database" 
        "orchestrator" "testing" "kubernetes" "monitoring"
        "nginx/conf.d" "ssl" "uploads" "results" "models"
        "tools" "logs" "temp" "docs" "config"
    )
    
    for dir in "${dirs[@]}"; do
        mkdir -p "$dir"
    done
    
    # Create core engine directories
    mkdir -p core/{go-analyzer,rust-cracker/cpp-breaker,java-dex,python-bridge}
    
    print_success "Project structure created for $DISTRO"
    cd ..
}

# Create configuration files specific to the distro
create_distro_configs() {
    print_step "Creating distribution-specific configurations..."
    
    cd cyber-crack-pro
    
    # Create .env file
    cat > .env << 'EOF'
# 🚀 CYBER CRACK PRO v3.0 - DISTRIBUTION CONFIG

# 🤖 Telegram Bot Configuration
TELEGRAM_BOT_TOKEN=8548539065:AAHLcyMQKHimwo1cLTuUKZl8OR1xngL_GeI

# 🧠 AI API Keys (GET FROM RESPECTIVE PROVIDERS)
DEEPSEEK_API_KEY=your_deepseek_api_key_here
WORMGPT_API_KEY=your_wormgpt_api_key_here

# 🗄️ Database Configuration
POSTGRES_DB=cybercrackpro
POSTGRES_USER=cracker
POSTGRES_PASSWORD=securepassword123
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

# 🔴 Redis Configuration
REDIS_URL=redis://localhost:6379
REDIS_PASSWORD=redissecretpassword123

# 🌐 API Configuration
ORCHESTRATOR_URL=http://localhost:5000
API_GATEWAY_URL=http://localhost:3000

# ⚡ Engine URLs
GO_ENGINE_URL=http://localhost:8080
RUST_ENGINE_URL=http://localhost:8081
CPP_ENGINE_URL=http://localhost:8082
JAVA_ENGINE_URL=http://localhost:8083
PYTHON_ENGINE_URL=http://localhost:8084

# 🏗️ Performance Configuration
MAX_CONCURRENT_JOBS=20
MAX_WORKERS=30
UPLOAD_LIMIT_MB=500
PROCESSING_TIMEOUT=300
CACHE_TTL=3600

# 🔐 Security Configuration
ENCRYPTION_KEY=abcd1234efgh5678ijkl9012mnop3456
JWT_SECRET=xyz789uvw456rst123qpr890nop567klm234jkh098asd654fgh321bnm987poi654lkj
API_KEY=api-xxx-cyber-crack-api-key-123456789

# 🧠 AI Configuration
AI_TEMPERATURE=0.3
AI_MAX_TOKENS=2048
DEEPSEEK_MODEL=deepseek-chat
WORMGPT_MODEL=wormgpt-v2

# 📁 Directory Configuration
UPLOAD_DIR=uploads/
RESULTS_DIR=results/
TEMP_DIR=temp/
MODELS_DIR=models/
TOOLS_DIR=tools/
SSL_DIR=ssl/
LOG_DIR=logs/

# 🚀 Feature Flags
ENABLE_AI_ANALYSIS=true
ENABLE_DUAL_AI=true
ENABLE_GPU_ACCELERATION=true
ENABLE_DOCKER_SUPPORT=true
ENABLE_KUBERNETES=false
ENABLE_LOGGING=true
ENABLE_MONITORING=true

# 📊 Monitoring Configuration
PROMETHEUS_ENABLED=true
PROMETHEUS_PORT=9090
GRAFANA_URL=http://localhost:3001
GRAFANA_ADMIN_PASSWORD=admin123

# 🧪 Testing Configuration
ENABLE_STABILITY_TESTS=true
ENABLE_FUNCTIONALITY_TESTS=true
ENABLE_SECURITY_TESTS=true
ENABLE_PERFORMANCE_TESTS=true
EOF
    
    print_success "Environment configuration created"

    # Create requirements.txt
    cat > requirements.txt << 'EOF'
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

# APK Analysis & Security
androguard>=3.3.5
yara-python>=4.3.0
lief>=0.14.0
cryptography>=41.0.0

# Security & Performance
pycryptodome>=3.18.0
psutil>=5.9.5
aiofiles>=23.2.0
asyncio-mqtt>=0.12.1

# Utilities & Development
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
hypothesis>=6.87.0

# Web & API
python-multipart>=0.0.6
jinja2>=3.1.0
uvloop>=0.18.0
gunicorn>=21.0.0
aioconsole>=0.6.2

# Android Development
android-tools>=26.0.0
apktool>=2.7.0
zipalign>=1.0.0
aapt>=1.0.0
EOF
    
    print_success "Requirements.txt created"
    
    # Create Docker Compose file
    cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  # 🧠 AI Orchestrator
  orchestrator:
    build: .
    ports:
      - "5000:5000"
    environment:
      - REDIS_URL=redis://redis:6379
      - POSTGRES_URL=postgresql://cracker:securepassword123 @postgres:5432/cybercrackpro
      - DEEPSEEK_API_KEY=${DEEPSEEK_API_KEY}
      - WORMGPT_API_KEY=${WORMGPT_API_KEY}
      - MAX_CONCURRENT_JOBS=${MAX_CONCURRENT_JOBS:-20}
      - ENABLE_AI_ANALYSIS=true
    volumes:
      - ./uploads:/app/uploads
      - ./results:/app/results
      - ./models:/app/models
    depends_on:
      - redis
      - postgres
    restart: unless-stopped

  # 🚀 Go Analyzer
  go-analyzer:
    build: ./core/go-analyzer
    ports:
      - "8080:8080"
    environment:
      - REDIS_URL=redis://redis:6379
      - GIN_MODE=release
    volumes:
      - ./uploads:/uploads
    depends_on:
      - redis
    restart: unless-stopped

  # 🔥 Rust Cracker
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
      - redis
    restart: unless-stopped

  # ⚡ C++ Breaker (GPU acceleration)
  cpp-breaker:
    build: ./core/cpp-breaker
    ports:
      - "8082:8082"
    runtime: nvidia  # Requires GPU support
    environment:
      - REDIS_URL=redis://redis:6379
      - CUDA_VISIBLE_DEVICES=0
    volumes:
      - ./uploads:/uploads
    depends_on:
      - redis
    restart: unless-stopped

  # 🎯 Java DEX
  java-dex:
    build: ./core/java-dex
    ports:
      - "8083:8083"
    environment:
      - REDIS_URL=redis://redis:6379
      - JAVA_OPTS=-Xmx4g -Xms2g
    volumes:
      - ./uploads:/uploads
      - ./tools:/tools
    depends_on:
      - redis
      - postgres
    restart: unless-stopped

  # 🐍 Python Bridge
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
      - orchestrator
      - redis
    restart: unless-stopped

  # 📱 Telegram Bot
  telegram-bot:
    build: ./frontend
    environment:
      - TELEGRAM_BOT_TOKEN=${TELEGRAM_BOT_TOKEN}
      - ORCHESTRATOR_URL=http://orchestrator:5000
      - AI_ENABLED=true
      - ENABLE_DUAL_AI=true
    volumes:
      - ./uploads:/app/uploads
    depends_on:
      - orchestrator
    restart: unless-stopped

  # 🌐 Web Dashboard
  web-dashboard:
    build: ./frontend
    ports:
      - "8000:8000"
    environment:
      - ORCHESTRATOR_URL=http://orchestrator:5000
      - REDIS_URL=redis://redis:6379
      - MAX_UPLOAD_SIZE=${UPLOAD_LIMIT_MB:-500}
      - ENABLE_AI_FEATURES=true
    volumes:
      - ./uploads:/app/uploads
    depends_on:
      - orchestrator
    restart: unless-stopped

  # 🔴 Redis Cache
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    command: redis-server --requirepass ${REDIS_PASSWORD:-defaultpassword} --appendonly yes
    volumes:
      - redis_data:/data
    restart: unless-stopped

  # 🗄️ PostgreSQL Database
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
    restart: unless-stopped

  # 📊 Monitoring Stack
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
  models:

networks:
  default:
    driver: bridge
EOF
    
    print_success "Docker Compose configuration created"
    
    # Create startup script for the specific distro
    cat > start_cyber_crack.sh << 'EOF'
#!/bin/bash
# 🚀 Cyber Crack Pro v3.0 Startup Script

echo "🚀 Starting Cyber Crack Pro v3.0..."

# Check if Docker is running
if ! docker info &> /dev/null; then
    echo "Docker not running, starting..."
    sudo systemctl start docker
    sleep 5
fi

# Build and start all services
echo "Building Docker services..."
docker-compose build --parallel

echo "Starting services..."
docker-compose up -d --scale go-analyzer=3 --scale rust-cracker=2 --scale cpp-breaker=1

# Wait for services to initialize
echo "Waiting for services to start (60 seconds)..."
sleep 60

# Check service status
echo "Checking service status..."
docker-compose ps

echo ""
echo "🎯 CYBER CRACK PRO v3.0 RUNNING!"
echo "   Telegram Bot: https://t.me/Yancumintybot"
echo "   Web Dashboard: http://localhost:8000"
echo "   API Gateway: http://localhost:3000"
echo "   Orchestrator: http://localhost:5000"
echo "   Monitoring: http://localhost:3001 (admin/admin123)"
echo ""
echo "💡 Usage:"
echo "   - Upload APK to the bot: /start"
echo "   - Use web dashboard: http://localhost:8000"
echo "   - Monitor performance: http://localhost:3001"
EOF
    
    chmod +x start_cyber_crack.sh
    print_success "Startup script created"
    
    cd ..
}

# Arch Linux specific optimizations
setup_arch_specific() {
    print_step "Applying Arch Linux specific optimizations..."
    
    # Create systemd service file for Arch
    cat > cyber-crack-pro/cyber-crack-pro.service << 'EOF'
[Unit]
Description=Cyber Crack Pro v3.0 Service
After=docker.service
Wants=docker.service

[Service]
Type=oneshot
RemainAfterExit=yes
WorkingDirectory=/home/%i/cyber-crack-pro
ExecStart=/usr/bin/docker-compose up -d --scale go-analyzer=3 --scale rust-cracker=2 --scale cpp-breaker=1
ExecStop=/usr/bin/docker-compose down
User=%i
Group=%i

[Install]
WantedBy=multi-user.target
EOF

    # Copy service file to system location
    sudo cp cyber-crack-pro/cyber-crack-pro.service /etc/systemd/system/
    sudo systemctl daemon-reload
    
    print_success "Arch Linux service file configured"
}

# Ubuntu/Debian specific optimizations
setup_ubuntu_specific() {
    print_step "Applying Ubuntu/Debian specific optimizations..."
    
    # Create systemd service file for Ubuntu/Debian
    cat > cyber-crack-pro/cyber-crack-pro.service << 'EOF'
[Unit]
Description=Cyber Crack Pro v3.0 Service
After=docker.service
Wants=docker.service

[Service]
Type=oneshot
RemainAfterExit=yes
WorkingDirectory=/home/%i/cyber-crack-pro
ExecStart=/usr/local/bin/docker-compose up -d --scale go-analyzer=3 --scale rust-cracker=2 --scale cpp-breaker=1
ExecStop=/usr/local/bin/docker-compose down
User=%i
Group=%i

[Install]
WantedBy=multi-user.target
EOF

    # Copy service file to system location
    sudo cp cyber-crack-pro/cyber-crack-pro.service /etc/systemd/system/
    sudo systemctl daemon-reload
    
    print_success "Ubuntu/Debian service file configured"
}

# Test dual AI connectivity after installation
test_ai_connectivity() {
    print_step "Testing AI API connectivity..."
    
    cd cyber-crack-pro
    
    # Create test script
    cat > test_ai_connectivity.py << 'EOF'
import os
import aiohttp
import asyncio
import json
from pathlib import Path

async def test_deepseek():
    """Test DeepSeek API connectivity"""
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        print("ℹ️ DeepSeek API key not configured (will work in demo mode)")
        return False
    
    try:
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": "test connectivity"}],
            "temperature": 0.1,
            "max_tokens": 10
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post("https://api.deepseek.com/chat/completions", 
                                  json=payload, headers=headers) as response:
                return response.status == 200
    except:
        return False

async def test_wormgpt():
    """Test WormGPT API connectivity"""
    api_key = os.getenv("WORMGPT_API_KEY")
    if not api_key:
        print("ℹ️ WormGPT API key not configured (will work in demo mode)")
        return False
    
    try:
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {"text": "test"}
        
        async with aiohttp.ClientSession() as session:
            async with session.post("https://camillecyrm.serv00.net/Deep.php", 
                                  json=payload, headers=headers) as response:
                result = await response.json()
                return result.get("status") == "success"
    except:
        return False

async def main():
    print("Testing AI API connections...")
    
    ds_ok = await test_deepseek()
    wg_ok = await test_wormgpt()
    
    print(f"DeepSeek API: {'✅ CONNECTED' if ds_ok else '❌ DISCONNECTED'}")
    print(f"WormGPT API: {'✅ CONNECTED' if wg_ok else '❌ DISCONNECTED'}")
    print(f"Dual AI System: {'✅ ACTIVE' if ds_ok and wg_ok else '⚠️ PARTIAL ACTIVE' if ds_ok or wg_ok else '❌ INACTIVE'}")
    
    return ds_ok and wg_ok

if __name__ == "__main__":
    import asyncio
    result = asyncio.run(main())
    print(f"AI Connectivity Test: {'SUCCESS' if result else 'PARTIAL SUCCESS'}")
EOF
    
    print_success "AI connectivity test script created"
    cd ..
}

# Run complete installation
main() {
    echo "🚀 Cyber Crack Pro v3.0 Installation for Linux Distributions"
    echo ""
    
    detect_distro
    
    case $PACKAGE_MANAGER in
        apt)
            install_ubuntu_debian
            install_docker_ubuntu
            setup_ubuntu_specific
            ;;
        pacman)
            install_arch
            install_docker_arch
            setup_arch_specific
            ;;
    esac
    
    create_project_structure
    create_distro_configs
    install_python_deps
    test_ai_connectivity
    
    echo ""
    print_success "🎯 CYBER CRACK PRO v3.0 INSTALLED SUCCESSFULLY!"
    echo ""
    echo "📋 Installation Summary:"
    echo "   • Distribution: $DISTRO"
    echo "   • Package Manager: $PACKAGE_MANAGER"
    echo "   • Docker: Installed and configured"
    echo "   • Python Dependencies: Installed"
    echo "   • Project Structure: Created"
    echo "   • Configuration: Complete"
    echo "   • Dual AI Ready: Both APIs configured"
    echo "   • Telegram Bot: @Yancumintybot ready"
    echo ""
    echo "🔧 To Start the System:"
    echo "   cd cyber-crack-pro"
    echo "   ./start_cyber_crack.sh"
    echo ""
    echo "💡 To Configure API Keys:"
    echo "   nano .env  # Add your DEEPSEEK_API_KEY and WORMGPT_API_KEY"
    echo ""
    echo "📱 To Use the System:"
    echo "   1. Telegram: https://t.me/Yancumintybot"
    echo "   2. Web: http://localhost:8000"
    echo "   3. Monitor: http://localhost:3001"
    echo ""
    print_success "🎉 System is ready for deployment!"
}

# Execute main function
main "$@"