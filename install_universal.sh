#!/bin/bash

echo "========================================"
echo "    INSTALASI CYBER CRACK PRO - UNIVERSAL"
echo "========================================"
echo "Skrip ini akan mendeteksi sistem operasi dan menjalankan instalasi yang sesuai"

# Fungsi untuk mendeteksi sistem operasi
detect_os() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        if [ -f /etc/os-release ]; then
            . /etc/os-release
            case $ID in
                ubuntu|debian)
                    echo "linux_debian"
                    ;;
                arch)
                    echo "linux_arch"
                    ;;
                fedora|centos|rhel|rocky|almalinux)
                    echo "linux_redhat"
                    ;;
                *)
                    echo "linux_unknown"
                    ;;
            esac
        elif [ -f /etc/redhat-release ]; then
            echo "linux_redhat"
        else
            echo "linux_unknown"
        fi
    elif [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
        echo "windows"
    else
        echo "unknown"
    fi
}

OS_TYPE=$(detect_os)

echo "Sistem operasi terdeteksi: $OS_TYPE"

case $OS_TYPE in
    "windows")
        echo " "
        echo "Sistem operasi Windows terdeteksi."
        echo "Menjalankan skrip instalasi Windows..."
        echo "Skrip install_all.bat harus dijalankan secara terpisah di Windows Command Prompt sebagai Administrator"
        echo "Silakan buka Command Prompt sebagai Administrator dan jalankan: install_all.bat"
        ;;
    "linux_debian")
        echo " "
        echo "Sistem Debian-based (Ubuntu/Debian) terdeteksi."
        echo "Menjalankan skrip instalasi Ubuntu/Debian..."
        if [ -f "install_ubuntu_debian.sh" ]; then
            chmod +x install_ubuntu_debian.sh
            ./install_ubuntu_debian.sh
        else
            echo "File install_ubuntu_debian.sh tidak ditemukan!"
            exit 1
        fi
        ;;
    "linux_arch")
        echo " "
        echo "Sistem Arch Linux terdeteksi."
        echo "Menjalankan skrip instalasi Arch Linux..."
        if [ -f "install_arch.sh" ]; then
            chmod +x install_arch.sh
            ./install_arch.sh
        else
            echo "File install_arch.sh tidak ditemukan!"
            exit 1
        fi
        ;;
    "linux_redhat")
        echo " "
        echo "Sistem Red Hat-based (CentOS/Fedora/Rocky) terdeteksi."
        echo "Menjalankan skrip instalasi Red Hat..."
        if [ -f "install_redhat.sh" ]; then
            chmod +x install_redhat.sh
            ./install_redhat.sh
        else
            echo "File install_redhat.sh tidak ditemukan!"
            exit 1
        fi
        ;;
    "linux_unknown")
        echo " "
        echo "Sistem Linux tidak dikenal terdeteksi."
        echo "Mencoba mendeteksi manajer paket dan menjalankan instalasi manual..."
        
        # Coba deteksi manajer paket
        if command -v apt &> /dev/null; then
            echo "Manajer paket apt terdeteksi (mirip Debian/Ubuntu)"
            echo "Menjalankan skrip instalasi Ubuntu/Debian..."
            if [ -f "install_ubuntu_debian.sh" ]; then
                chmod +x install_ubuntu_debian.sh
                ./install_ubuntu_debian.sh
            else
                echo "File install_ubuntu_debian.sh tidak ditemukan!"
                exit 1
            fi
        elif command -v pacman &> /dev/null; then
            echo "Manajer paket pacman terdeteksi (Arch Linux)"
            echo "Menjalankan skrip instalasi Arch Linux..."
            if [ -f "install_arch.sh" ]; then
                chmod +x install_arch.sh
                ./install_arch.sh
            else
                echo "File install_arch.sh tidak ditemukan!"
                exit 1
            fi
        elif command -v dnf &> /dev/null || command -v yum &> /dev/null; then
            echo "Manajer paket dnf/yum terdeteksi (Red Hat/CentOS/Fedora)"
            echo "Menjalankan skrip instalasi Red Hat..."
            if [ -f "install_redhat.sh" ]; then
                chmod +x install_redhat.sh
                ./install_redhat.sh
            else
                echo "File install_redhat.sh tidak ditemukan!"
                exit 1
            fi
        else
            echo "Tidak dapat menemukan manajer paket yang didukung (apt, pacman, dnf, yum)"
            echo "Silakan instal dependensi secara manual berdasarkan dokumentasi sistem Anda"
            exit 1
        fi
        ;;
    *)
        echo " "
        echo "Sistem operasi tidak didukung atau tidak dikenal: $OS_TYPE"
        echo "Silakan gunakan sistem operasi yang didukung:"
        echo "- Windows 10/11"
        echo "- Ubuntu/Debian"
        echo "- Arch Linux"
        echo "- CentOS/Fedora/Rocky Linux"
        exit 1
        ;;
esac

echo " "
echo "========================================"
echo "    PROSES INSTALASI SELESAI"
echo "========================================"
echo " "
echo "Pastikan untuk:"
echo "1. Mengisi file .env dengan kunci API yang sesuai"
echo "2. Melakukan konfigurasi tambahan jika diperlukan"
echo "3. Menguji sistem sebelum digunakan"
echo " "
echo "Jika mengalami masalah, periksa log instalasi di atas."