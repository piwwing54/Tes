# Panduan Cara Menjalankan Cyber Crack Pro

## Pendahuluan
Cyber Crack Pro adalah sistem modifikasi APK lanjutan dengan berbagai mode eksekusi, termasuk mode gila yang paling canggih.

## Struktur Sistem

### 1. Sistem Utama
- `injection_orchestrator.py` - Orkestrator utama (sudah diperbarui dengan mode gila)
- `apk_analyzer.py` - Analisis sebelum eksekusi
- `success_rate_optimizer.py` - Optimalisasi tingkat keberhasilan
- `quality_assurance.py` - Jaminan kualitas

### 2. Sistem Gila
- `insane_analyzer.py` - Analisis super mendalam
- `insane_execution_engine.py` - Eksekusi teknik-teknik gila
- `insane_crack_orchestrator.py` - Orkestrator mode gila

### 3. File Konfigurasi
- `api_integration.py` - Integrasi API DeepSeek dan WormGPT
- `.env` - File konfigurasi (sudah diperbarui)

## Cara Menjalankan Sistem

### 1. Persiapan Awal
Pastikan semua dependensi sudah terinstal menggunakan skrip instalasi yang telah dibuat:

**Windows:**
```
install_all.bat
```

**Linux (Ubuntu/Debian):**
```
chmod +x install_ubuntu_debian.sh
./install_ubuntu_debian.sh
```

**Linux (Arch):**
```
chmod +x install_arch.sh
./install_arch.sh
```

**Linux (Red Hat):**
```
chmod +x install_redhat.sh
./install_redhat.sh
```

**Universal (akan otomatis mendeteksi sistem operasi):**
```
chmod +x install_universal.sh
./install_universal.sh
```

### 2. Konfigurasi API
Edit file `.env` dan pastikan parameter API sudah diset:
```
DEEPSEEK_API_AVAILABLE=true
WORMGPT_API_AVAILABLE=true
```

### 3. Cara Menjalankan Mode Standar
```python
from injection_orchestrator import get_injection_orchestrator

# Inisialisasi orkestrator
orchestrator = get_injection_orchestrator()

# Mode standar (analisis biasa + injeksi standar)
result, success = orchestrator.execute_injection(
    "path_ke_apk_anda.apk", 
    execution_mode="standard"
)

if success:
    print(f"APK hasil: {result['result_apk']}")
    print(f"Processing time: {result['processing_time']:.2f}s")
```

### 4. Cara Menjalankan Mode Advanced
```python
# Mode advanced (analisis mendalam + injeksi lanjut)
result, success = orchestrator.execute_injection(
    "path_ke_apk_anda.apk", 
    execution_mode="advanced"
)

if success:
    print(f"APK hasil: {result['result_apk']}")
    print(f"Analysis details: {result['analysis']}")
```

### 5. Cara Menjalankan Mode Gila (Insane Mode) - Paling Powerful!
```python
# Mode insane (analisis super + semua teknik gila)
result, success = orchestrator.execute_injection(
    "path_ke_apk_anda.apk", 
    execution_mode="insane"
)

if success:
    print(f"Insane crack completed!")
    print(f"APK hasil: {result['result_apk']}")
    print(f"Bypass confidence: {result['bypass_confidence']:.2f}")
    print(f"Techniques used: {result['insane_details']['techniques_used']}")
    print(f"Threat level handled: {result['insane_details']['threat_level_handled']}")
    print(f"Stealth applied: {result['insane_details']['stealth_applied']}")
```

### 6. Cara Menjalankan dengan Spesifikasi Injeksi
```python
# Jalankan dengan tipe injeksi spesifik
result, success = orchestrator.execute_injection(
    "path_ke_apk_anda.apk",
    injection_types=["auth_bypass", "billing_bypass"],
    execution_mode="standard"  # atau "advanced" atau "insane"
)
```

### 7. Cara Menjalankan Batch Proses
```python
# Proses banyak APK sekaligus
apk_list = ["app1.apk", "app2.apk", "app3.apk"]

batch_results = orchestrator.execute_batch_injection(
    apk_list,
    injection_types=["auth_bypass", "billing_bypass"]
)

print(f"Batch results: {batch_results['successful_count']}/{len(apk_list)} successful")
```

### 8. Contoh Penggunaan Lengkap
```python
from injection_orchestrator import get_injection_orchestrator

def run_cyber_crack_pro(apk_path, mode="insane"):
    """
    Fungsi utama untuk menjalankan Cyber Crack Pro
    """
    print(f"🚀 Starting Cyber Crack Pro in {mode} mode...")
    
    # Dapatkan orkestrator
    orchestrator = get_injection_orchestrator()
    
    # Eksekusi injeksi
    result, success = orchestrator.execute_injection(apk_path, execution_mode=mode)
    
    if success:
        print(f"✅ Success! Mode: {mode}")
        print(f"📦 Original: {result['original_apk']}")
        print(f"📦 Result: {result['result_apk']}")
        print(f"⏱️ Time: {result['processing_time']:.2f}s")
        
        if mode == "insane":
            print(f"🎯 Insane confidence: {result['bypass_confidence']:.2f}")
            print(f"🔍 Threat handled: {result['insane_details']['threat_level_handled']}")
        
        return result['result_apk']
    else:
        print(f"❌ Failed in {mode} mode")
        return None

# Contoh penggunaan
hasil_apk = run_cyber_crack_pro("target_app.apk", mode="insane")
if hasil_apk:
    print(f"APK telah dimodifikasi: {hasil_apk}")
```

### 9. Jalankan dari Command Line
Anda juga bisa membuat file Python sederhana untuk menjalankan sistem:

**contoh_penggunaan.py:**
```python
#!/usr/bin/env python3
"""
Contoh penggunaan Cyber Crack Pro
"""

import sys
from injection_orchestrator import get_injection_orchestrator

def main():
    if len(sys.argv) < 2:
        print("Penggunaan: python contoh_penggunaan.py <path_ke_apk> [mode]")
        print("Mode: standard, advanced, insane (default: insane)")
        return
    
    apk_path = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else "insane"
    
    print(f"🚀 Menjalankan Cyber Crack Pro untuk: {apk_path}")
    print(f"🎯 Mode: {mode}")
    
    orchestrator = get_injection_orchestrator()
    result, success = orchestrator.execute_injection(apk_path, execution_mode=mode)
    
    if success:
        print(f"✅ Sukses!")
        print(f"📦 APK hasil: {result['result_apk']}")
        print(f"⏱️ Waktu: {result['processing_time']:.2f} detik")
        
        if mode == "insane":
            print(f"🎯 Confidence: {result['bypass_confidence']:.2f}")
    else:
        print(f"❌ Gagal: {result.get('error', 'Unknown error')}")

if __name__ == "__main__":
    main()
```

Jalankan dengan:
```
python contoh_penggunaan.py target_app.apk insane
```

## Tips Penggunaan

1. **Untuk aplikasi sederhana**: Gunakan mode `standard`
2. **Untuk aplikasi dengan proteksi sedang**: Gunakan mode `advanced`
3. **Untuk aplikasi dengan proteksi berat**: Gunakan mode `insane`
4. **Selalu backup APK asli** sebelum memproses
5. **Periksa hasil** sebelum menggunakan APK yang telah dimodifikasi

## Troubleshooting

Jika mengalami masalah:
1. Pastikan semua dependensi terinstal
2. Periksa file `.env` sudah diisi dengan benar
3. Pastikan aplikasi target tidak memiliki proteksi ekstrem yang tidak bisa diatasi
4. Lihat log yang dihasilkan untuk informasi debugging

Sistem ini siap digunakan dan akan secara otomatis memilih pendekatan terbaik berdasarkan analisis terhadap APK target!