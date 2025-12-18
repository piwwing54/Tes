# Panduan Sistem Bot Telegram - Cyber Crack Pro

## Ringkasan
Bot Telegram adalah antarmuka utama untuk Cyber Crack Pro yang memungkinkan pengguna upload APK dan memprosesnya menggunakan sistem canggih kami.

## Fitur Bot Telegram

### 1. Upload File
- Mendukung file APK hingga 500MB
- Validasi otomatis format file
- Proses upload aman dan efisien

### 2. Mode Pemrosesan
- **/standard** - Mode standar untuk aplikasi sederhana
- **/advanced** - Mode lanjut untuk aplikasi dengan proteksi sedang
- **/insane** - Mode gila untuk aplikasi dengan proteksi berat

### 3. Antarmuka Mudah
- Perintah sederhana dengan `/command`
- Status real-time selama proses
- Hasil langsung dikirim kembali sebagai file

## Cara Menjalankan Bot

### 1. Konfigurasi
Pastikan file `.env` memiliki token bot yang benar:
```
TELEGRAM_BOT_TOKEN=token_bot_anda_disini
```

### 2. Instalasi Dependensi
Pastikan semua dependensi terinstal:
```
# Jalankan sesuai sistem operasi Anda
./install_universal.sh
```

### 3. Jalankan Bot
```bash
python telegram_crack_bot.py
```

## Perintah Bot

| Perintah | Deskripsi |
|----------|-----------|
| `/start` | Memulai bot dan menampilkan welcome message |
| `/help` | Menampilkan bantuan penggunaan |
| `/status` | Menampilkan status sistem |
| `/standard` | Mengaktifkan mode standar |
| `/advanced` | Mengaktifkan mode lanjut |
| `/insane` | Mengaktifkan mode gila (paling powerful) |

## Alur Penggunaan

1. **Mulai Bot**: Kirim `/start` ke bot
2. **Pilih Mode**: Gunakan `/standard`, `/advanced`, atau `/insane`
3. **Upload APK**: Kirim file APK (maks 500MB)
4. **Tunggu Proses**: Bot akan memproses dan memberi notifikasi
5. **Dapatkan Hasil**: APK hasil proses akan dikirim kembali

## Mode Pemrosesan

### Standard Mode
- Cocok untuk: Aplikasi sederhana tanpa proteksi berat
- Kecepatan: Cepat
- Teknik: Injeksi standar

### Advanced Mode  
- Cocok untuk: Aplikasi dengan proteksi sedang
- Kecepatan: Sedang
- Teknik: Analisis mendalam + injeksi lanjut

### Insane Mode (Paling Powerful!)
- Cocok untuk: Aplikasi dengan proteksi berat
- Kecepatan: Terkadang lebih lama tapi lebih powerful
- Teknik: Semua teknik gila + AI assistance + stealth

## Teknologi yang Digunakan

- **aiogram**: Framework bot Telegram
- **Cyber Crack Pro**: Inti sistem pemrosesan
- **File Upload**: Sistem upload aman
- **Real-time Status**: Update proses langsung
- **Auto-Analysis**: Analisis otomatis sebelum eksekusi

## Keamanan

- Validasi file untuk mencegah eksekusi berbahaya
- Pembatasan ukuran file
- Proses terisolasi
- Logging menyeluruh

## Troubleshooting

Jika bot tidak merespon:
1. Periksa token bot di `.env`
2. Pastikan port tidak diblokir
3. Cek log untuk pesan error
4. Pastikan semua dependensi terinstal

Bot siap digunakan dan akan secara otomatis memilih pendekatan terbaik berdasarkan analisis terhadap APK yang diupload!