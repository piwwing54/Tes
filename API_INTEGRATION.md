# Panduan Integrasi API - DeepSeek & WormGPT

File ini menjelaskan bagaimana integrasi API DeepSeek dan WormGPT bekerja dalam sistem Cyber Crack Pro.

## File-file yang terlibat:

1. `api_integration.py` - Implementasi utama untuk mengakses API
2. `ai_config.py` - Konfigurasi dan manajemen API
3. `.env` - File konfigurasi (sudah diperbarui)

## Cara Kerja API

### 1. DeepSeek API
- Menggunakan metode scraping ke https://chat-deep.ai/
- Tidak memerlukan kunci API
- Mengambil nonce dari halaman utama dan menggunakannya untuk permintaan chat
- Model yang digunakan: deepseek-chat

### 2. WormGPT API
- Menggunakan endpoint: https://camillecyrm.serv00.net/Deep.php
- Tidak memerlukan kunci API
- Mengelola ID percakapan untuk sesi berkelanjutan
- Bisa membuat percakapan baru atau melanjutkan percakapan yang sudah ada

## Penggunaan dalam kode

### Menggunakan satu API:
```python
from ai_config import get_ai_config

ai_config = get_ai_config()

# Menggunakan DeepSeek
result = ai_config.query_deepseek("pesan Anda di sini")

# Menggunakan WormGPT
result = ai_config.query_wormgpt("pesan Anda di sini")
```

### Menggunakan kedua API:
```python
from ai_config import get_ai_config

ai_config = get_ai_config()

# Query ke kedua API sekaligus
results = ai_config.query_both_apis("pesan Anda di sini")
deepseek_response = results['deepseek']
wormgpt_response = results['wormgpt']
```

### Analisis APK khusus:
```python
from ai_config import get_ai_config

ai_config = get_ai_config()

# Fungsi khusus untuk analisis APK
apk_analysis_data = "hasil analisis teknis APK Anda"
analysis_results = ai_config.analyze_apk_with_ais(apk_analysis_data)
```

## Status API

Status ketersediaan API diatur di file `.env`:
- `DEEPSEEK_API_AVAILABLE=true` - mengaktifkan integrasi DeepSeek
- `WORMGPT_API_AVAILABLE=true` - mengaktifkan integrasi WormGPT

## Penanganan Kesalahan

- Jika API tidak tersedia atau gagal, sistem akan mengembalikan pesan error
- Sistem akan tetap berfungsi meskipun salah satu API tidak tersedia
- Logging error tersedia untuk debugging

## Catatan Penting

- API ini tidak memerlukan kunci API tradisional
- Ketersediaan layanan tergantung pada domain asal
- Pastikan untuk mengikuti ketentuan layanan dari masing-masing penyedia API
- Gunakan API ini secara bertanggung jawab sesuai dengan kebijakan penggunaan