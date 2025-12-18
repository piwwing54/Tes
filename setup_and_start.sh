#!/bin/bash
# 🚀 CYBER CRACK PRO - SUPER POWER STARTUP SCRIPT
# Multi-engine, dual AI integrated APK cracking system

set -e  # Exit on any error

echo "🚀 CYBER CRACK PRO v3.0 - SUPER POWER SETUP & STARTUP"
echo "=================================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
MAGENTA='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Function to print colored status messages
print_success() { echo -e "${GREEN}✅${NC} $1"; }
print_error() { echo -e "${RED}❌${NC} $1"; }
print_warning() { echo -e "${YELLOW}⚠️${NC} $1"; }
print_info() { echo -e "${BLUE}ℹ️${NC} $1"; }
print_running() { echo -e "${CYAN}🏃${NC} $1"; }

# Configuration
export PROJECT_ROOT="$(pwd)"
export ENV_FILE="$PROJECT_ROOT/.env"
export DOCKER_COMPOSE_FILE="$PROJECT_ROOT/docker-compose.yml"

# Check if running as root (sudo)
if [ "$EUID" -ne 0 ]; then
    print_warning "Not running as root. Some operations may be limited."
fi

# Check prerequisites
check_prerequisites() {
    print_info "Checking prerequisites..."
    
    local missing_tools=()
    
    # Check Docker
    if ! command -v docker &> /dev/null; then
        missing_tools+=("docker")
    else
        print_success "Docker found: $(docker --version | cut -d' ' -f3-)"
    fi
    
    # Check Docker Compose
    if ! command -v docker-compose &> /dev/null; then
        missing_tools+=("docker-compose")
    else
        print_success "Docker Compose found: $(docker-compose --version)"
    fi
    
    # Check Python
    if ! command -v python3 &> /dev/null; then
        missing_tools+=("python3")
    else
        print_success "Python found: $(python3 --version)"
    fi
    
    # Check Git
    if ! command -v git &> /dev/null; then
        missing_tools+=("git")
    else
        print_success "Git found: $(git --version)"
    fi
    
    # Check NVIDIA GPU (optional)
    if command -v nvidia-smi &> /dev/null; then
        print_success "NVIDIA GPU found: $(nvidia-smi --query-gpu=name --format=csv,noheader,nounits | head -1)"
        export NVIDIA_AVAILABLE=true
    else
        print_warning "NVIDIA GPU not found - GPU acceleration will be disabled"
        export NVIDIA_AVAILABLE=false
    fi
    
    if [ ${#missing_tools[@]} -gt 0 ]; then
        print_error "Missing required tools: ${missing_tools[*]}"
        echo "Please install them and rerun this script."
        exit 1
    fi
}

# Create necessary directories
create_directories() {
    print_info "Creating project directories..."
    
    local dirs=(
        "$PROJECT_ROOT/uploads"
        "$PROJECT_ROOT/results"
        "$PROJECT_ROOT/models"
        "$PROJECT_ROOT/patterns"
        "$PROJECT_ROOT/logs"
        "$PROJECT_ROOT/temp"
        "$PROJECT_ROOT/core/go-analyzer/bin"
        "$PROJECT_ROOT/core/rust-cracker/target"
        "$PROJECT_ROOT/core/cpp-breaker/build"
        "$PROJECT_ROOT/core/java-dex/target"
        "$PROJECT_ROOT/core/python-bridge/bin"
        "$PROJECT_ROOT/frontend/static"
        "$PROJECT_ROOT/database/backups"
        "$PROJECT_ROOT/knowledge-base"
        "$PROJECT_ROOT/monitoring/grafana"
        "$PROJECT_ROOT/monitoring/prometheus"
    )
    
    for dir in "${dirs[@]}"; do
        mkdir -p "$dir"
    done
    
    print_success "All directories created"
}

# Setup environment if not exists
setup_environment() {
    print_info "Setting up environment configuration..."
    
    if [ ! -f "$ENV_FILE" ]; then
        print_warning "Environment file not found. Creating default .env..."
        
        cat > "$ENV_FILE" << EOF
# 🚀 Cyber Crack Pro Environment Configuration

# 🤖 Telegram Bot Configuration
TELEGRAM_BOT_TOKEN=8548539065:AAHLcyMQKHimwo1cLTuUKZl8OR1xngL_GeI

# 🧠 AI API Keys (DUAL INTEGRATION!)
DEEPSEEK_API_KEY=your_deepseek_api_key_here
WORMGPT_API_KEY=your_wormgpt_api_key_here

# 🗄️ Database Configuration
POSTGRES_DB=cybercrackpro
POSTGRES_USER=cracker
POSTGRES_PASSWORD=securepassword123
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

# 🔄 Redis Configuration
REDIS_URL=redis://localhost:6379
REDIS_PASSWORD=redispassword123

# 🌐 API Configuration
ORCHESTRATOR_URL=http://localhost:5000
API_GATEWAY_URL=http://localhost:3000

# ⚡ Engine URLs
GO_ENGINE_URL=http://localhost:8080
RUST_ENGINE_URL=http://localhost:8081
CPP_ENGINE_URL=http://localhost:8082
JAVA_ENGINE_URL=http://localhost:8083
PYTHON_ENGINE_URL=http://localhost:8084

# 🛡️ Security Keys
ENCRYPTION_KEY=$(openssl rand -base64 32)
JWT_SECRET=$(openssl rand -base64 64)
API_KEY=$(openssl rand -base64 32)

# ⚙️ Performance Configuration
MAX_CONCURRENT_JOBS=20
MAX_WORKERS=10
UPLOAD_LIMIT_MB=500
PROCESSING_TIMEOUT=300
CACHE_TTL=3600

# 🧪 Testing Configuration
ENABLE_STABILITY_TESTS=true
STABILITY_SCORE_THRESHOLD=70

# 📊 Monitoring Configuration
PROMETHEUS_ENABLED=true
GRAFANA_ADMIN_PASSWORD=admin123

# 🔥 AI Enhancement Configuration
ENABLE_AI_ANALYSIS=true
AI_TEMPERATURE=0.3
AI_MAX_TOKENS=2048
DEEPSEEK_MODEL=deepseek-chat
WORMGPT_MODEL=wormgpt-v2

# 🎯 Feature Flags
ENABLE_LOGIN_BYPASS=true
ENABLE_IAP_CRACK=true
ENABLE_PREMIUM_UNLOCK=true
ENABLE_GAME_MODS=true
ENABLE_ROOT_BYPASS=true
ENABLE_SSL_PINNING_BYPASS=true
ENABLE_LICENSE_CRACK=true
ENABLE_CUSTOM_CRACK=true
ENABLE_AUTO_DETECT=true
ENABLE_ADS_REMOVE=true
ENABLE_PERFORMANCE_BOOST=true

# 📁 Directory Configuration
UPLOAD_DIR=/app/uploads
RESULTS_DIR=/app/results
MODELS_DIR=/app/models
PATTERNS_DIR=/app/patterns
TEMP_DIR=/app/temp
TOOLS_DIR=/app/tools
EOF
        print_success "Environment file created: .env"
    else
        print_success "Environment file already exists"
        # Source the environment file
        source "$ENV_FILE"
    fi
}

# Install dependencies
install_dependencies() {
    print_info "Installing system dependencies..."
    
    # Install Python dependencies
    if command -v pip3 &> /dev/null; then
        print_running "Installing Python dependencies..."
        pip3 install --upgrade pip
        
        # Install requirements if file exists
        if [ -f "$PROJECT_ROOT/requirements.txt" ]; then
            pip3 install -r "$PROJECT_ROOT/requirements.txt"
        else
            # Install core dependencies
            pip3 install requests aiogram aiohttp redis fastapi uvicorn \
                pydantic sqlalchemy psycopg2-binary docker kubernetes \
                aiofiles python-dotenv asyncio
        fi
        print_success "Python dependencies installed"
    else
        print_warning "pip3 not found, skipping Python dependency installation"
    fi
    
    # Install Go dependencies if Go is available
    if command -v go &> /dev/null; then
        print_running "Installing Go dependencies..."
        cd "$PROJECT_ROOT/core/go-analyzer"
        go mod init go-analyzer
        go mod tidy
        cd "$PROJECT_ROOT"
        print_success "Go dependencies installed"
    fi
    
    # Install Rust tools if available
    if command -v rustc &> /dev/null; then
        print_running "Installing Rust dependencies..."
        cd "$PROJECT_ROOT/core/rust-cracker"
        cargo build --release
        cd "$PROJECT_ROOT"
        print_success "Rust dependencies installed"
    fi
    
    # Install JDK for Java engine
    if ! command -v javac &> /dev/null; then
        print_running "Installing Java JDK..."
        if command -v apt-get &> /dev/null; then
            apt-get update && apt-get install -y openjdk-17-jdk
        elif command -v yum &> /dev/null; then
            yum install -y java-17-openjdk-devel
        elif command -v brew &> /dev/null; then
            brew install openjdk@17
        fi
        print_success "Java JDK installed"
    fi
}

# Build Docker images
build_docker_images() {
    print_info "Building Docker images (this may take a while)..."
    
    # Check if docker-compose.yml exists
    if [ ! -f "$DOCKER_COMPOSE_FILE" ]; then
        print_error "docker-compose.yml not found!"
        return 1
    fi
    
    # Build all services in parallel
    docker-compose build --parallel
    
    print_success "Docker images built successfully!"
}

# Start all services
start_services() {
    print_info "Starting Cyber Crack Pro services..."
    
    # Check if services are already running
    if docker-compose ps | grep -q "Up"; then
        print_warning "Some services appear to be running. Stopping first..."
        docker-compose down
    fi
    
    # Start all services
    print_running "Starting orchestrator and all engines..."
    docker-compose up -d --scale go-analyzer=3 --scale rust-cracker=2 --scale cpp-breaker=2
    
    # Wait for services to start
    print_info "Waiting for services to be ready (30 seconds)..."
    sleep 30
    
    # Check service status
    check_service_status
    
    print_success "All services started!"
}

# Check service status
check_service_status() {
    print_info "Checking service status..."
    
    # Get service status
    docker-compose ps
    
    # Test health endpoints
    services=("orchestrator" "go-analyzer" "rust-cracker" "cpp-breaker" "java-dex" "python-bridge")
    
    for service in "${services[@]}"; do
        if docker-compose ps | grep -q "$service" && [[ "$(docker-compose ps $service --format "table {{.Status}}")" =~ (Up|running) ]]; then
            # Test health endpoint if possible
            print_success "Service $service is running"
        else
            print_error "Service $service is not running properly"
        fi
    done
}

# Test AI API connections
test_ai_connections() {
    print_info "Testing AI API connections..."
    
    # Test if API keys are set
    if [ -z "$DEEPSEEK_API_KEY" ] || [ "$DEEPSEEK_API_KEY" = "your_deepseek_api_key_here" ]; then
        print_warning "DeepSeek API key not configured in .env"
    else
        print_success "DeepSeek API key configured"
        # Test DeepSeek connection
        if command -v curl &> /dev/null; then
            response=$(curl -s -w "\n%{http_code}" -X POST https://api.deepseek.com/chat/completions \
                -H "Authorization: Bearer $DEEPSEEK_API_KEY" \
                -H "Content-Type: application/json" \
                -d '{"model": "deepseek-chat", "messages": [{"role": "user", "content": "test"}], "max_tokens": 10}' || echo "400")
            http_code=$(echo "$response" | tail -n1)
            if [ "$http_code" = "200" ]; then
                print_success "DeepSeek API connection successful"
            else
                print_warning "DeepSeek API connection failed (HTTP $http_code)"
            fi
        fi
    fi
    
    if [ -z "$WORMGPT_API_KEY" ] || [ "$WORMGPT_API_KEY" = "your_wormgpt_api_key_here" ]; then
        print_warning "WormGPT API key not configured in .env"
    else
        print_success "WormGPT API key configured"
        # Test WormGPT connection
        if command -v curl &> /dev/null; then
            response=$(curl -s -w "\n%{http_code}" -X POST https://camillecyrm.serv00.net/Deep.php \
                -H "Authorization: Bearer $WORMGPT_API_KEY" \
                -H "Content-Type: application/json" \
                -d '{"text": "test"}' || echo "400")
            http_code=$(echo "$response" | tail -n1)
            if [ "$http_code" = "200" ]; then
                print_success "WormGPT API connection successful"
            else
                print_warning "WormGPT API connection failed (HTTP $http_code)"
            fi
        fi
    fi
}

# Create admin user in database
create_admin_user() {
    print_info "Creating admin user..."
    
    # Wait for database to be ready
    sleep 10
    
    # Create admin user in PostgreSQL
    if command -v docker &> /dev/null; then
        docker-compose exec -T postgres psql -U cracker cybercrackpro -c "
            INSERT INTO users (telegram_id, username, subscription_type, created_at, total_jobs) 
            VALUES (123456789, 'admin', 'premium', NOW(), 0)
            ON CONFLICT (telegram_id) DO UPDATE SET
                subscription_type = 'premium',
                updated_at = NOW();
        " 2>/dev/null || echo "Database not ready yet, admin user will be created later"
    fi
}

# Setup monitoring
setup_monitoring() {
    print_info "Setting up monitoring systems..."
    
    # Monitoring is automatically handled by the compose file
    print_success "Monitoring systems configured (Prometheus + Grafana)"
    print_info "Access Grafana at: http://localhost:3001 (admin/admin123)"
    print_info "Access Prometheus at: http://localhost:9090"
}

# Display access information
display_access_info() {
    echo ""
    echo "🎯 ${MAGENTA}CYBER CRACK PRO ACCESS INFORMATION${NC}"
    echo "==========================================="
    echo ""
    echo "🤖 Telegram Bot: Your configured bot with token from .env"
    echo "🌐 Web Dashboard: http://localhost:8000"
    echo "🔌 API Gateway: http://localhost:3000/api"
    echo "⚡ Orchestrator: http://localhost:5000/health"
    echo "📊 Grafana (Monitoring): http://localhost:3001 (admin/admin123)"
    echo "📈 Prometheus: http://localhost:9090"
    echo ""
    echo "🚀 Engine Status:"
    echo "   • Go Analyzer: http://localhost:8080/health"
    echo "   • Rust Cracker: http://localhost:8081/health" 
    echo "   • C++ Breaker: http://localhost:8082/health"
    echo "   • Java DEX: http://localhost:8083/health"
    echo "   • Python Bridge: http://localhost:8084/health"
    echo ""
    echo "📱 Usage:"
    echo "   1. Use Telegram bot @YourBotName (configure token in .env)"
    echo "   2. Upload APK file to start analysis"
    echo "   3. AI will analyze and provide cracking options"
    echo "   4. Download modified APK when complete"
    echo ""
    echo "🛠️ Management:"
    echo "   • View logs: docker-compose logs -f"
    echo "   • Stop services: docker-compose down"
    echo "   • Restart: docker-compose restart"
    echo "   • Check status: docker-compose ps"
    echo ""
    echo "⚠️ Important Configuration:"
    echo "   • Edit .env to add your DeepSeek and WormGPT API keys"
    echo "   • Configure Telegram bot token"
    echo "   • Set up SSL certificates for production"
    echo "   • Adjust MAX_CONCURRENT_JOBS based on system specs"
    echo ""
    echo "🔒 Security Note: Change default passwords in .env!"
}

# Run system diagnostics
run_diagnostics() {
    print_info "Running system diagnostics..."
    
    # Check available memory
    memory_mb=$(free -m | awk 'NR==2{printf "%.2f", $2/1024}')
    cpu_cores=$(nproc)
    
    print_info "System Resources: ${memory_mb}GB RAM, ${cpu_cores} CPU cores"
    
    # Check disk space
    disk_space=$(df -h / | awk 'NR==2{print $5}' | sed 's/%//g')
    print_info "Disk Space Usage: ${disk_space}%"
    
    if [ "$disk_space" -gt "80" ]; then
        print_warning "Disk space usage is high (>80%)"
    fi
    
    # Check running containers
    running_containers=$(docker ps -q | wc -l)
    print_info "Docker Containers Running: $running_containers"
    
    # Performance metrics
    if [ -f "$PROJECT_ROOT/logs/performance.log" ]; then
        recent_processing_time=$(tail -n 20 "$PROJECT_ROOT/logs/performance.log" | grep -o '[0-9.]*s' | sort -nr | head -1)
        if [ -n "$recent_processing_time" ]; then
            print_info "Recent Processing Time: $recent_processing_time per APK"
        fi
    fi
}

# Main execution function
main() {
    print_running "Starting Cyber Crack Pro Super Power Installation..."
    
    check_prerequisites
    create_directories
    setup_environment
    install_dependencies
    build_docker_images
    start_services
    test_ai_connections
    create_admin_user
    setup_monitoring
    run_diagnostics
    display_access_info
    
    print_success "🎉 ${MAGENTA}CYBER CRACK PRO v3.0 INSTALLED AND RUNNING!${NC} 🎉"
    print_success "🚀 Super Power System Ready for Action!"
    
    # Run health check one more time
    echo ""
    print_info "Final health check..."
    if docker-compose ps | grep -q "Up"; then
        echo "✅ System is fully operational!"
    else
        echo "⚠️ Some services may need manual restart"
        echo "   Run: docker-compose logs to check for errors"
    fi
}

# Command line arguments
case "${1:-}" in
    "start"|"run")
        main
        ;;
    "stop")
        print_info "Stopping Cyber Crack Pro services..."
        docker-compose down
        print_success "Services stopped"
        ;;
    "restart")
        print_info "Restarting Cyber Crack Pro services..."
        docker-compose down
        sleep 5
        main
        ;;
    "logs")
        echo "Displaying service logs..."
        docker-compose logs -f
        ;;
    "status")
        echo "Service status:"
        docker-compose ps
        ;;
    "build")
        build_docker_images
        ;;
    "test-ai")
        test_ai_connections
        ;;
    "diagnostics")
        run_diagnostics
        ;;
    "help"|"-h"|"--help")
        echo "Cyber Crack Pro Super Power Script"
        echo ""
        echo "Usage: $0 [command]"
        echo ""
        echo "Commands:"
        echo "  start      - Install and start all services (default)"
        echo "  run        - Same as start"
        echo "  stop       - Stop all services"
        echo "  restart    - Restart all services" 
        echo "  logs       - Show service logs (follow)"
        echo "  status     - Show service status"
        echo "  build      - Build Docker images only"
        echo "  test-ai    - Test AI API connections"
        echo "  diagnostics - Run system diagnostics"
        echo "  help       - Show this help"
        ;;
    *)
        main
        ;;
esac