@echo off
echo.
echo ================================================
echo    INSTALASI SEMUA DEPENDENSI CYBER CRACK PRO
echo ================================================
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Skrip ini harus dijalankan sebagai Administrator
    echo Klik kanan pada file ini dan pilih "Run as administrator"
    pause
    exit /b 1
)

echo.
echo 1. MEMERIKSA INSTALASI PYTHON
echo -------------------------------
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python tidak ditemukan. Menginstal Python...
    winget install -e --id Python.Python.3
    if %errorlevel% neq 0 (
        echo Gagal menginstal Python. Silakan instal secara manual dari python.org
        pause
        exit /b 1
    )
) else (
    echo Python sudah terinstal
)

echo.
echo 2. MEMERIKSA INSTALASI PIP
echo ---------------------------
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Pip tidak ditemukan. Menginstal pip...
    python -m ensurepip --upgrade
    if %errorlevel% neq 0 (
        echo Gagal menginstal pip
        pause
        exit /b 1
    )
) else (
    echo Pip sudah terinstal
)

echo.
echo 3. MEMERIKSA INSTALASI GIT
echo ---------------------------
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Git tidak ditemukan. Menginstal Git...
    winget install -e --id Git.Git
    if %errorlevel% neq 0 (
        echo Gagal menginstal Git. Silakan instal secara manual dari git-scm.com
        pause
        exit /b 1
    )
) else (
    echo Git sudah terinstal
)

echo.
echo 4. MEMERIKSA INSTALASI DOCKER
echo ------------------------------
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Docker tidak ditemukan. Menginstal Docker...
    echo Silakan instal Docker Desktop dari https://www.docker.com/products/docker-desktop
    echo Pastikan WSL 2 diaktifkan jika Anda menggunakan Windows 10/11
    pause
    exit /b 1
) else (
    echo Docker sudah terinstal
)

echo.
echo 5. MEMERIKSA INSTALASI NODE.JS
echo -------------------------------
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Node.js tidak ditemukan. Menginstal Node.js...
    winget install -e --id OpenJS.NodeJS
    if %errorlevel% neq 0 (
        echo Gagal menginstal Node.js. Silakan instal secara manual dari nodejs.org
        pause
        exit /b 1
    )
) else (
    echo Node.js sudah terinstal
)

echo.
echo 6. MEMERIKSA INSTALASI NPM
echo ---------------------------
npm --version >nul 2>&1
if %errorlevel% neq 0 (
    echo NPM tidak ditemukan. Menginstal NPM...
    echo NPM biasanya terinstal bersama Node.js
    pause
    exit /b 1
) else (
    echo NPM sudah terinstal
)

echo.
echo 7. MEMERIKSA INSTALASI RUST
echo ----------------------------
rustc --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Rust tidak ditemukan. Menginstal Rust...
    curl -sSf https://sh.rustup.rs | sh -s -- -y
    if %errorlevel% neq 0 (
        echo Gagal menginstal Rust. Silakan instal secara manual dari https://www.rust-lang.org/tools/install
        pause
        exit /b 1
    )
    REM Refresh environment variables
    call "C:\Users\%USERNAME%\.cargo\env"
) else (
    echo Rust sudah terinstal
)

echo.
echo 8. MEMERIKSA INSTALASI GOLANG
echo ------------------------------
go version >nul 2>&1
if %errorlevel% neq 0 (
    echo Go tidak ditemukan. Menginstal Go...
    winget install -e --id GoLang.Go
    if %errorlevel% neq 0 (
        echo Gagal menginstal Go. Silakan instal secara manual dari https://golang.org/dl/
        pause
        exit /b 1
    )
) else (
    echo Go sudah terinstal
)

echo.
echo 9. MEMERIKSA INSTALASI JAVA
echo ----------------------------
java -version >nul 2>&1
if %errorlevel% neq 0 (
    echo Java tidak ditemukan. Menginstal Java...
    winget install -e --id EclipseAdoptium.Temurin.11.JDK
    if %errorlevel% neq 0 (
        echo Gagal menginstal Java. Silakan instal secara manual dari https://adoptium.net/
        pause
        exit /b 1
    )
) else (
    echo Java sudah terinstal
)

echo.
echo 10. MEMERIKSA INSTALASI MAVEN
echo -------------------------------
mvn --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Maven tidak ditemukan. Menginstal Maven...
    winget install -e --id Apache.Maven
    if %errorlevel% neq 0 (
        echo Gagal menginstal Maven. Silakan instal secara manual dari https://maven.apache.org/download.cgi
        pause
        exit /b 1
    )
) else (
    echo Maven sudah terinstal
)

echo.
echo 11. MEMERIKSA INSTALASI REDIS
echo -------------------------------
redis-cli --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Redis tidak ditemukan. Menginstal Redis...
    winget install -e --id Microsoft.Redis-Server
    if %errorlevel% neq 0 (
        echo Gagal menginstal Redis. Silakan instal secara manual dari https://redis.io/download
        echo Atau gunakan Redis melalui Docker
    )
) else (
    echo Redis sudah terinstal
)

echo.
echo 12. MEMERIKSA INSTALASI POSTGRESQL
echo -----------------------------------
psql --version >nul 2>&1
if %errorlevel% neq 0 (
    echo PostgreSQL tidak ditemukan. Menginstal PostgreSQL...
    winget install -e --id PostgreSQL.PostgreSQL
    if %errorlevel% neq 0 (
        echo Gagal menginstal PostgreSQL. Silakan instal secara manual dari https://www.postgresql.org/download/
        echo Atau gunakan PostgreSQL melalui Docker
    )
) else (
    echo PostgreSQL sudah terinstal
)

echo.
echo 13. MENGINSTAL DEPENDENSI PYTHON
echo ---------------------------------
echo Menginstal dependensi Python dari requirements.txt...
pip install --upgrade pip
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Gagal menginstal dependensi Python
    pause
    exit /b 1
) else (
    echo Dependensi Python berhasil diinstal
)

echo.
echo 14. MENGINSTAL DEPENDENSI RUST
echo -------------------------------
echo Menginstal dependensi Rust dari Cargo.toml...
cd /d "C:\Users\Pongo\OneDrive\Documents\project_AI\cyber-crack-pro"
cargo build --release
if %errorlevel% neq 0 (
    echo Gagal menginstal dependensi Rust
    pause
    exit /b 1
) else (
    echo Dependensi Rust berhasil diinstal
)

echo.
echo 15. MENGINSTAL DEPENDENSI NODE.JS
echo ----------------------------------
echo Menginstal dependensi Node.js dari package.json...
cd /d "C:\Users\Pongo\OneDrive\Documents\project_AI\cyber-crack-pro"
npm install
if %errorlevel% neq 0 (
    echo Gagal menginstal dependensi Node.js
    pause
    exit /b 1
) else (
    echo Dependensi Node.js berhasil diinstal
)

echo.
echo 16. MENGINSTAL DEPENDENSI GO
echo -----------------------------
echo Menginstal dependensi Go dari go.mod...
cd /d "C:\Users\Pongo\OneDrive\Documents\project_AI\cyber-crack-pro"
go mod tidy
if %errorlevel% neq 0 (
    echo Gagal menginstal dependensi Go
    pause
    exit /b 1
) else (
    echo Dependensi Go berhasil diinstal
)

echo.
echo 17. MENGINSTAL DEPENDENSI JAVA
echo -------------------------------
echo Menginstal dependensi Java dari pom.xml...
cd /d "C:\Users\Pongo\OneDrive\Documents\project_AI\cyber-crack-pro"
mvn clean install -DskipTests
if %errorlevel% neq 0 (
    echo Gagal menginstal dependensi Java
    pause
    exit /b 1
) else (
    echo Dependensi Java berhasil diinstal
)

echo.
echo 18. MEMBUAT FILE KONFIGURASI .ENV
echo ----------------------------------
if not exist ".env" (
    echo Membuat file konfigurasi .env...
    echo TELEGRAM_BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN > .env
    echo DEEPSEEK_API_KEY=YOUR_DEEPSEEK_API_KEY >> .env
    echo WORMGPT_API_KEY=YOUR_WORMGPT_API_KEY >> .env
    echo REDIS_URL=redis://localhost:6379 >> .env
    echo POSTGRES_URL=postgresql://localhost:5432/cybercrackpro >> .env
    echo MAX_CONCURRENT_JOBS=10 >> .env
    echo UPLOAD_LIMIT_MB=500 >> .env
    echo PROCESSING_TIMEOUT=300 >> .env
    echo SECRET_KEY=your_secret_key_here >> .env
    echo DEBUG=true >> .env
    echo.
    echo File .env telah dibuat. Silakan isi dengan nilai yang sesuai.
)

echo.
echo 19. MENJALANKAN DOCKER COMPOSE
echo -------------------------------
echo Menyiapkan kontainer Docker...
cd /d "C:\Users\Pongo\OneDrive\Documents\project_AI\cyber-crack-pro"
docker-compose up -d --build
if %errorlevel% neq 0 (
    echo Gagal menjalankan Docker Compose
    echo Pastikan Docker Desktop berjalan
) else (
    echo Docker Compose berhasil dijalankan
)

echo.
echo ================================================
echo    INSTALASI BERHASIL DISELESAIKAN
echo ================================================
echo.
echo Semua dependensi telah diinstal.
echo.
echo Untuk menjalankan sistem secara penuh:
echo 1. Pastikan Docker Desktop berjalan
echo 2. Jalankan: docker-compose up -d
echo 3. Atau untuk versi pengembangan: docker-compose -f docker-compose.yml -f docker-compose.dev.yml up --build
echo.
echo Pastikan untuk mengisi file .env dengan kunci API yang sesuai
echo sebelum menjalankan sistem.
echo.
echo Selamat! Cyber Crack Pro siap digunakan.
echo ================================================
pause