#!/bin/bash

echo "========================================"
echo "    INSTALASI CYBER CRACK PRO - RED HAT (CentOS/Fedora/Rocky)"
echo "========================================"

# Cek apakah user menjalankan dengan sudo
if [[ $EUID -eq 0 ]]; then
   echo "Jalankan skrip ini tanpa sudo: ./install_redhat.sh"
   exit 1
fi

# Deteksi distribusi
if [ -f /etc/os-release ]; then
    . /etc/os-release
    DISTRO=$NAME
    VERSION=$VERSION_ID
else
    echo "Tidak dapat mendeteksi distribusi Linux."
    exit 1
fi

echo "Distribusi terdeteksi: $DISTRO $VERSION"

# Update package database
echo "Memperbarui daftar paket..."
if command -v dnf &> /dev/null; then
    sudo dnf update -y
elif command -v yum &> /dev/null; then
    sudo yum update -y
else
    echo "Tidak dapat menemukan manajer paket yang didukung (dnf/yum)"
    exit 1
fi

echo " "
echo "1. MEMERIKSA DAN MENGINSTAL PYTHON"
echo "---------------------------------"
if ! command -v python3 &> /dev/null; then
    echo "Python3 tidak ditemukan. Menginstal..."
    if command -v dnf &> /dev/null; then
        sudo dnf install -y python3 python3-pip
    elif command -v yum &> /dev/null; then
        sudo yum install -y python3 python3-pip
    fi
else
    echo "Python3 sudah terinstal: $(python3 --version)"
fi

echo " "
echo "2. MEMERIKSA DAN MENGINSTAL GIT"
echo "------------------------------"
if ! command -v git &> /dev/null; then
    echo "Git tidak ditemukan. Menginstal..."
    if command -v dnf &> /dev/null; then
        sudo dnf install -y git
    elif command -v yum &> /dev/null; then
        sudo yum install -y git
    fi
else
    echo "Git sudah terinstal: $(git --version)"
fi

echo " "
echo "3. MEMERIKSA DAN MENGINSTAL DOCKER"
echo "---------------------------------"
if ! command -v docker &> /dev/null; then
    echo "Docker tidak ditemukan. Menginstal..."
    if command -v dnf &> /dev/null; then
        # Fedora
        if [ "$NAME" = "Fedora" ]; then
            sudo dnf install -y dnf-plugins-core
            sudo dnf config-manager --add-repo https://download.docker.com/linux/fedora/docker-ce.repo
            sudo dnf install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
        # Rocky Linux / AlmaLinux / CentOS 8+
        else
            sudo dnf install -y dnf-plugins-core
            sudo dnf config-manager --set-enabled crb
            sudo dnf install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
        fi
    elif command -v yum &> /dev/null; then
        # CentOS 7
        sudo yum install -y yum-utils
        sudo yum-config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
        sudo yum install -y docker-ce docker-ce-cli containerd.io
    fi
    sudo systemctl enable docker
    sudo systemctl start docker
    sudo usermod -aG docker $USER
else
    echo "Docker sudah terinstal: $(docker --version)"
fi

echo " "
echo "4. MEMERIKSA DAN MENGINSTAL NODE.JS"
echo "----------------------------------"
if ! command -v node &> /dev/null; then
    echo "Node.js tidak ditemukan. Menginstal..."
    if command -v dnf &> /dev/null; then
        sudo dnf install -y nodejs npm
    elif command -v yum &> /dev/null; then
        sudo yum install -y nodejs npm
    fi
else
    echo "Node.js sudah terinstal: $(node --version)"
fi

echo " "
echo "5. MEMERIKSA DAN MENGINSTAL RUST"
echo "-------------------------------"
if ! command -v rustc &> /dev/null; then
    echo "Rust tidak ditemukan. Menginstal..."
    curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
    source ~/.cargo/env
else
    echo "Rust sudah terinstal: $(rustc --version)"
fi

echo " "
echo "6. MEMERIKSA DAN MENGINSTAL GOLANG"
echo "---------------------------------"
if ! command -v go &> /dev/null; then
    echo "Go tidak ditemukan. Menginstal..."
    if command -v dnf &> /dev/null; then
        sudo dnf install -y golang
    elif command -v yum &> /dev/null; then
        sudo yum install -y golang
    fi
else
    echo "Go sudah terinstal: $(go version)"
fi

echo " "
echo "7. MEMERIKSA DAN MENGINSTAL JAVA"
echo "-------------------------------"
if ! command -v java &> /dev/null; then
    echo "Java tidak ditemukan. Menginstal..."
    if command -v dnf &> /dev/null; then
        sudo dnf install -y java-11-openjdk-devel
    elif command -v yum &> /dev/null; then
        sudo yum install -y java-11-openjdk-devel
    fi
else
    echo "Java sudah terinstal: $(java -version 2>&1 | head -n 1)"
fi

echo " "
echo "8. MEMERIKSA DAN MENGINSTAL MAVEN"
echo "--------------------------------"
if ! command -v mvn &> /dev/null; then
    echo "Maven tidak ditemukan. Menginstal..."
    if command -v dnf &> /dev/null; then
        sudo dnf install -y maven
    elif command -v yum &> /dev/null; then
        sudo yum install -y maven
    fi
else
    echo "Maven sudah terinstal: $(mvn --version | head -n 1)"
fi

echo " "
echo "9. MEMERIKSA DAN MENGINSTAL REDIS"
echo "---------------------------------"
if ! command -v redis-server &> /dev/null; then
    echo "Redis tidak ditemukan. Menginstal..."
    if command -v dnf &> /dev/null; then
        sudo dnf install -y redis
    elif command -v yum &> /dev/null; then
        sudo yum install -y redis
    fi
    sudo systemctl enable redis
    sudo systemctl start redis
else
    echo "Redis sudah terinstal: $(redis-server --version 2>&1 | head -n 1)"
fi

echo " "
echo "10. MEMERIKSA DAN MENGINSTAL POSTGRESQL"
echo "-------------------------------------"
if ! command -v psql &> /dev/null; then
    echo "PostgreSQL tidak ditemukan. Menginstal..."
    if command -v dnf &> /dev/null; then
        sudo dnf install -y postgresql-server postgresql-contrib
        sudo postgresql-setup --initdb
        sudo systemctl enable postgresql
        sudo systemctl start postgresql
        # Set password for postgres user
        sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'postgres';"
    elif command -v yum &> /dev/null; then
        sudo yum install -y postgresql-server postgresql-contrib
        sudo postgresql-setup initdb
        sudo systemctl enable postgresql
        sudo systemctl start postgresql
        # Set password for postgres user
        sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'postgres';"
    fi
else
    echo "PostgreSQL sudah terinstal: $(psql --version)"
fi

echo " "
echo "11. MENGINSTAL DEPENDENSI PYTHON"
echo "-------------------------------"
echo "Menginstal dependensi Python dari requirements.txt..."
pip3 install --user --upgrade pip
pip3 install --user -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Gagal menginstal dependensi Python"
    exit 1
else
    echo "Dependensi Python berhasil diinstal"
fi

echo " "
echo "12. MENGINSTAL DEPENDENSI RUST"
echo "----------------------------"
echo "Menginstal dependensi Rust dari Cargo.toml..."
source ~/.cargo/env
cd "$(dirname "$0")"
cargo build --release
if [ $? -ne 0 ]; then
    echo "Gagal menginstal dependensi Rust"
    exit 1
else
    echo "Dependensi Rust berhasil diinstal"
fi

echo " "
echo "13. MENGINSTAL DEPENDENSI NODE.JS"
echo "-------------------------------"
echo "Menginstal dependensi Node.js dari package.json..."
cd "$(dirname "$0")"
npm install
if [ $? -ne 0 ]; then
    echo "Gagal menginstal dependensi Node.js"
    exit 1
else
    echo "Dependensi Node.js berhasil diinstal"
fi

echo " "
echo "14. MENGINSTAL DEPENDENSI GO"
echo "---------------------------"
echo "Menginstal dependensi Go dari go.mod..."
cd "$(dirname "$0")"
go mod tidy
if [ $? -ne 0 ]; then
    echo "Gagal menginstal dependensi Go"
    exit 1
else
    echo "Dependensi Go berhasil diinstal"
fi

echo " "
echo "15. MENGINSTAL DEPENDENSI JAVA"
echo "----------------------------"
echo "Menginstal dependensi Java dari pom.xml..."
cd "$(dirname "$0")"
mvn clean install -DskipTests
if [ $? -ne 0 ]; then
    echo "Gagal menginstal dependensi Java"
    exit 1
else
    echo "Dependensi Java berhasil diinstal"
fi

echo " "
echo "16. MEMBUAT FILE KONFIGURASI .ENV"
echo "---------------------------------"
if [ ! -f ".env" ]; then
    echo "Membuat file konfigurasi .env..."
    cat > .env << EOF
TELEGRAM_BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
DEEPSEEK_API_KEY=YOUR_DEEPSEEK_API_KEY
WORMGPT_API_KEY=YOUR_WORMGPT_API_KEY
REDIS_URL=redis://localhost:6379
POSTGRES_URL=postgresql://localhost:5432/cybercrackpro
MAX_CONCURRENT_JOBS=10
UPLOAD_LIMIT_MB=500
PROCESSING_TIMEOUT=300
SECRET_KEY=your_secret_key_here
DEBUG=true
EOF
    echo "File .env telah dibuat. Silakan isi dengan nilai yang sesuai."
fi

echo " "
echo "17. MENJALANKAN DOCKER COMPOSE"
echo "----------------------------"
echo "Menyiapkan kontainer Docker..."
cd "$(dirname "$0")"
docker-compose up -d --build
if [ $? -ne 0 ]; then
    echo "Gagal menjalankan Docker Compose"
    echo "Pastikan Docker berjalan"
else
    echo "Docker Compose berhasil dijalankan"
fi

echo " "
echo "========================================"
echo "    INSTALASI BERHASIL DISELESAIKAN"
echo "========================================"
echo " "
echo "Semua dependensi telah diinstal."
echo " "
echo "Untuk menjalankan sistem secara penuh:"
echo "1. Pastikan Docker berjalan"
echo "2. Jalankan: docker-compose up -d"
echo "3. Atau untuk versi pengembangan: docker-compose -f docker-compose.yml -f docker-compose.dev.yml up --build"
echo " "
echo "Pastikan untuk mengisi file .env dengan kunci API yang sesuai"
echo "sebelum menjalankan sistem."
echo " "
echo "Catatan: Anda mungkin perlu login ke Docker dan mengatur ulang sesi terminal"
echo "setelah instalasi selesai untuk mengakses perintah yang baru diinstal."
echo " "
echo "Selamat! Cyber Crack Pro siap digunakan."
echo "========================================"