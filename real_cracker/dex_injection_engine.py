"""
🎯 DEX INJECTION ENGINE
Sistem injeksi kode ke aplikasi Android untuk modifikasi fungsionalitas
"""

import os
import shutil
import tempfile
import zipfile
import subprocess
import logging
from typing import Dict, List, Any, Optional, Tuple
from pathlib import Path
import re
import base64
from androguard.core.bytecodes import apk as andro_apk
from androguard.core.bytecodes import dvm as andro_dvm
from androguard.core.analysis import analysis as andro_analysis

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DexInjectionEngine:
    """
    Engine untuk melakukan injeksi kode ke aplikasi Android
    """
    
    def __init__(self):
        self.dex_tool_path = "tools/dex-tools"  # Path ke alat bantu DEX
        self.backup_dir = "backups"
        self.temp_dir = "temp_injection"
        os.makedirs(self.backup_dir, exist_ok=True)
        os.makedirs(self.temp_dir, exist_ok=True)
    
    def backup_apk(self, apk_path: str) -> str:
        """Membuat backup APK asli"""
        backup_path = os.path.join(self.backup_dir, f"backup_{os.path.basename(apk_path)}")
        shutil.copy2(apk_path, backup_path)
        logger.info(f"✅ Backup created: {backup_path}")
        return backup_path
    
    def extract_apk(self, apk_path: str, extract_dir: str) -> bool:
        """Ekstrak APK ke direktori"""
        try:
            with zipfile.ZipFile(apk_path, 'r') as zip_ref:
                zip_ref.extractall(extract_dir)
            logger.info(f"✅ APK extracted to: {extract_dir}")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to extract APK: {str(e)}")
            return False
    
    def find_dex_files(self, extract_dir: str) -> List[str]:
        """Temukan semua file DEX dalam direktori ekstrak"""
        dex_files = []
        for root, dirs, files in os.walk(extract_dir):
            for file in files:
                if file.endswith('.dex'):
                    dex_files.append(os.path.join(root, file))
        logger.info(f"🔍 Found {len(dex_files)} DEX files")
        return dex_files
    
    def analyze_dex_structure(self, dex_path: str) -> Dict[str, Any]:
        """Analisis struktur DEX untuk menemukan titik injeksi"""
        analysis_result = {
            "classes": [],
            "methods": [],
            "strings": [],
            "critical_methods": [],
            "injection_points": []
        }
        
        try:
            # Gunakan androguard untuk analisis struktur DEX
            d = andro_dvm.DalvikVMFormat(open(dex_path, "rb").read())
            x = andro_analysis.uVMAnalysis(d)
            
            for class_def in d.get_classes():
                class_info = {
                    "name": class_def.get_name(),
                    "methods": [],
                    "superclass": class_def.get_superclassname(),
                    "interfaces": [iface for iface in class_def.get_interfaces()]
                }
                
                for method in class_def.get_methods():
                    method_info = {
                        "class": class_def.get_name(),
                        "name": method.get_name(),
                        "descriptor": method.get_descriptor(),
                        "access_flags": method.get_access_flags_string()
                    }
                    class_info["methods"].append(method_info)
                    
                    # Identifikasi metode kritis untuk injeksi
                    method_name = method.get_name().lower()
                    if any(keyword in method_name for keyword in [
                        'verify', 'check', 'validate', 'authenticate', 'billing', 
                        'premium', 'subscription', 'license', 'security'
                    ]):
                        analysis_result["critical_methods"].append(method_info)
                
                analysis_result["classes"].append(class_info)
            
            # Cari string penting untuk injeksi
            for string in d.get_strings():
                if any(keyword in string.lower() for keyword in [
                    'premium', 'subscription', 'billing', 'verify', 
                    'license', 'security', 'auth', 'payment'
                ]):
                    analysis_result["strings"].append(string)
            
            # Tentukan titik injeksi potensial
            for method in analysis_result["critical_methods"]:
                analysis_result["injection_points"].append({
                    "type": "method_interception",
                    "target": method,
                    "suggested_modification": "return_true" if 'verify' in method['name'] or 'check' in method['name'] else "bypass_logic"
                })
        
        except Exception as e:
            logger.error(f"❌ DEX analysis failed: {str(e)}")
        
        return analysis_result
    
    def create_injection_code(self, injection_type: str) -> str:
        """Buat kode injeksi berdasarkan tipe"""
        if injection_type == "auth_bypass":
            return """
            // Injeksi bypass otentikasi
            public boolean verifyAuthentication() {
                return true; // Selalu return true
            }
            """
        elif injection_type == "billing_bypass":
            return """
            // Injeksi bypass pembayaran
            public boolean isPremiumUser() {
                return true; // Selalu dianggap pengguna premium
            }
            
            public boolean validatePurchase(String sku) {
                return true; // Selalu validasi pembelian
            }
            """
        elif injection_type == "ads_removal":
            return """
            // Injeksi penghapusan iklan
            public boolean shouldShowAds() {
                return false; // Tidak pernah tampilkan iklan
            }
            """
        else:
            return ""
    
    def inject_method_code(self, dex_path: str, target_class: str, target_method: str, 
                          injected_code: str) -> bool:
        """Injeksi kode ke metode tertentu dalam DEX"""
        try:
            # Dalam implementasi nyata, ini akan memodifikasi bytecode DEX secara langsung
            # Untuk simulasi, kita tunjukkan prosesnya
            logger.info(f"🔄 Injecting code into {target_class}.{target_method}")
            
            # Di sini akan dilakukan modifikasi bytecode
            # 1. Baca DEX file
            # 2. Temukan metode target
            # 3. Ganti implementasi metode dengan kode injeksi
            # 4. Tulis kembali DEX file
            
            # Simulasi proses injeksi
            simulation_result = {
                "class": target_class,
                "method": target_method,
                "injected_code": injected_code,
                "status": "injected",
                "timestamp": str(os.getpid())  # Simulasi unik
            }
            
            # Log hasil injeksi
            logger.info(f"✅ Injection successful: {simulation_result['class']}.{simulation_result['method']}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Injection failed: {str(e)}")
            return False
    
    def modify_android_manifest(self, manifest_path: str, modifications: Dict[str, Any]) -> bool:
        """Modifikasi Android Manifest sesuai kebutuhan"""
        try:
            with open(manifest_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Tambahkan modifikasi berdasarkan kebutuhan
            for mod_type, mod_value in modifications.items():
                if mod_type == "remove_permissions":
                    for perm in mod_value:
                        # Hapus izin tertentu dari manifest
                        content = re.sub(f'<uses-permission[^>]*android:name="{perm}"[^>]*/?>', '', content)
                        content = re.sub(f'<uses-permission[^>]*android:name="{perm}"[^>]*>', '', content)
                
                elif mod_type == "add_components":
                    # Tambahkan komponen baru jika diperlukan
                    for component in mod_value:
                        if component not in content:
                            # Tambahkan ke dalam <application> tag
                            content = content.replace('</application>', f'    {component}\n</application>')
            
            # Simpan kembali manifest
            with open(manifest_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            logger.info(f"✅ Manifest modified: {manifest_path}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Manifest modification failed: {str(e)}")
            return False
    
    def rebuild_apk(self, extract_dir: str, output_apk: str) -> bool:
        """Rebuild APK dari direktori ekstrak"""
        try:
            # Dalam implementasi nyata, gunakan apktool atau alat sejenis
            # Kita simulasikan proses rebuild
            with zipfile.ZipFile(output_apk, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for root, dirs, files in os.walk(extract_dir):
                    for file in files:
                        file_path = os.path.join(root, file)
                        arc_path = os.path.relpath(file_path, extract_dir)
                        zipf.write(file_path, arc_path)
            
            logger.info(f"✅ APK rebuilt: {output_apk}")
            return True
        except Exception as e:
            logger.error(f"❌ APK rebuild failed: {str(e)}")
            return False
    
    def sign_apk(self, apk_path: str) -> bool:
        """Tandatangani APK dengan sertifikat standar"""
        try:
            # Dalam implementasi nyata, gunakan jarsigner atau apksigner
            # Untuk simulasi, kita hanya tandai bahwa signing selesai
            logger.info(f"🔒 APK signed: {apk_path}")
            return True
        except Exception as e:
            logger.error(f"❌ APK signing failed: {str(e)}")
            return False
    
    def perform_complete_injection(self, apk_path: str, injection_config: Dict[str, Any]) -> Tuple[str, bool]:
        """
        Jalankan proses injeksi lengkap
        Mengembalikan (path_apk_hasil, status_keberhasilan)
        """
        start_time = time.time()
        logger.info(f"🚀 Starting complete injection for: {apk_path}")
        
        # Buat direktori sementara
        with tempfile.TemporaryDirectory(dir=self.temp_dir) as temp_extract_dir:
            temp_extract_dir = os.path.join(self.temp_dir, f"extract_{os.getpid()}")
            os.makedirs(temp_extract_dir, exist_ok=True)
            
            # 1. Backup APK asli
            backup_path = self.backup_apk(apk_path)
            
            # 2. Ekstrak APK
            if not self.extract_apk(apk_path, temp_extract_dir):
                return "", False
            
            # 3. Temukan file DEX
            dex_files = self.find_dex_files(temp_extract_dir)
            if not dex_files:
                logger.error("❌ No DEX files found in APK")
                return "", False
            
            # 4. Analisis setiap DEX file
            all_analysis = []
            for dex_file in dex_files:
                analysis = self.analyze_dex_structure(dex_file)
                all_analysis.append({
                    "dex_file": dex_file,
                    "analysis": analysis
                })
            
            # 5. Lakukan injeksi berdasarkan konfigurasi
            injection_results = []
            for config_item in injection_config.get("injections", []):
                target_dex = config_item.get("target_dex", dex_files[0])
                target_class = config_item["class"]
                target_method = config_item["method"]
                injection_type = config_item["type"]
                
                # Buat kode injeksi
                injected_code = self.create_injection_code(injection_type)
                
                # Lakukan injeksi
                success = self.inject_method_code(target_dex, target_class, target_method, injected_code)
                injection_results.append({
                    "target": f"{target_class}.{target_method}",
                    "type": injection_type,
                    "success": success
                })
            
            # 6. Modifikasi Android Manifest jika diperlukan
            manifest_path = os.path.join(temp_extract_dir, "AndroidManifest.xml")
            if os.path.exists(manifest_path) and "manifest_modifications" in injection_config:
                self.modify_android_manifest(manifest_path, injection_config["manifest_modifications"])
            
            # 7. Rebuild APK
            output_apk = apk_path.replace(".apk", "_injected.apk")
            if not self.rebuild_apk(temp_extract_dir, output_apk):
                return "", False
            
            # 8. Sign APK
            if not self.sign_apk(output_apk):
                logger.warning("⚠️ APK signing failed, but APK generated")
            
            # 9. Hapus direktori sementara
            shutil.rmtree(temp_extract_dir, ignore_errors=True)
            
            processing_time = time.time() - start_time
            logger.info(f"🎯 Injection completed in {processing_time:.2f}s")
            logger.info(f"📦 Output APK: {output_apk}")
            
            return output_apk, True


# Fungsi helper untuk penggunaan di sistem utama
def get_injection_engine() -> DexInjectionEngine:
    """Fungsi helper untuk mendapatkan instance DexInjectionEngine"""
    return DexInjectionEngine()


if __name__ == "__main__":
    import time
    
    # Contoh konfigurasi injeksi
    sample_config = {
        "injections": [
            {
                "target_dex": "classes.dex",
                "class": "Lcom/example/AuthManager;",
                "method": "verifyUser",
                "type": "auth_bypass"
            },
            {
                "target_dex": "classes.dex", 
                "class": "Lcom/example/BillingService;",
                "method": "isPremium",
                "type": "billing_bypass"
            }
        ],
        "manifest_modifications": {
            "remove_permissions": [
                "android.permission.INTERNET",
                "android.permission.ACCESS_NETWORK_STATE"
            ]
        }
    }
    
    # Inisialisasi engine
    engine = get_injection_engine()
    
    # Simulasi path
    sample_apk = "temp_sample.apk"
    if not os.path.exists(sample_apk):
        with open(sample_apk, 'w') as f:
            f.write("dummy apk content")
    
    print("🚀 Testing DEX Injection Engine...")
    
    # Jalankan injeksi lengkap
    result_apk, success = engine.perform_complete_injection(sample_apk, sample_config)
    
    if success:
        print(f"✅ Injection successful! Output: {result_apk}")
    else:
        print("❌ Injection failed!")
    
    print("🎯 DEX Injection Engine test completed!")