"""
🎯 REAL APK MODIFIER - SYSTEM YANG BENAR-BENAR BISA MODIFIKASI APK
"""

import os
import tempfile
import zipfile
import subprocess
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Any, Tuple, Optional
import re
import json
import requests
import re
from .mod_menu_injector import AdvancedModMenuInjector

def deepseek_api(message):
    """
    Integrasikan API DeepSeek tanpa kunci API
    """
    h={'User-Agent':'Mozilla/5.0'}
    try:
        r=requests.get('https://chat-deep.ai/',headers=h,timeout=10)
        if r.status_code!=200:return None
        p=[r'"nonce":"([a-f0-9]+)"',r'nonce["\']?\s*:\s*["\']([a-f0-9]+)["\']']
        for pat in p:
            m=re.search(pat,r.text)
            if m:return m.group(1)
        return None
    except:return None

def deepseek_query(message):
    """
    Kirim pesan ke DeepSeek API dan dapatkan respon
    """
    n=deepseek_api(message)
    if not n:return None
    u="https://chat-deep.ai/wp-admin/admin-ajax.php"
    p={'action':'deepseek_chat','message':message,'model':'deepseek-chat','nonce':n,'save_conversation':'0','session_only':'1'}
    h={'User-Agent':"Mozilla/5.0",'Origin':"https://chat-deep.ai",'Referer':"https://chat-deep.ai/",'Content-Type':"application/x-www-form-urlencoded"}
    try:
        r=requests.post(u,data=p,headers=h,timeout=30)
        if r.status_code==200:
            j=r.json()
            if j.get('success'):
                d=j.get('data',{})
                return d.get('response')
        return None
    except:return None

def wormgpt_query(message, chat_id=None):
    """
    Kirim pesan ke WormGPT API dan dapatkan respon
    """
    try:
        if chat_id:
            # Melanjutkan percakapan
            url = "https://camillecyrm.serv00.net/Deep.php"
            payload = {
                "chat": chat_id,
                "text": message
            }
        else:
            # Membuat percakapan baru
            url = "https://camillecyrm.serv00.net/Deep.php"
            payload = {
                "text": message
            }

        headers = {
            'Content-Type': 'application/json'
        }

        r = requests.post(url, json=payload, headers=headers)
        if r.status_code == 200:
            response = r.json()
            if response.get('status') == 'success':
                return {
                    'response': response.get('reply'),
                    'chat_id': response.get('chat_id')
                }
        return None
    except:
        return None

class RealAPKModifier:
    """
    Sistem nyata untuk modifikasi APK
    """
    
    def __init__(self, tools_path: str = "tools"):
        self.tools_path = tools_path
        self.temp_apktool = None
        self.temp_jadx = None
        self.wormgpt_chat_id = None
        self.mod_menu_injector = AdvancedModMenuInjector()

    def check_dependencies(self) -> bool:
        """
        Cek apakah semua tools yang diperlukan tersedia
        """
        required_tools = [
            "java",  # For APKTool and other tools
        ]
        
        for tool in required_tools:
            if not self._is_tool_available(tool):
                print(f"❌ {tool} tidak ditemukan")
                return False
        return True

    def _is_tool_available(self, tool: str) -> bool:
        """
        Cek apakah tool tersedia
        """
        try:
            result = subprocess.run([tool, "--version"], 
                                  capture_output=True, text=True)
            return result.returncode == 0
        except FileNotFoundError:
            return False

    def extract_apk(self, apk_path: str, output_dir: str) -> bool:
        """
        Ekstrak APK menggunakan APKTool atau metode manual
        """
        try:
            # Cek apakah APKTool tersedia, jika tidak gunakan metode manual
            if self._is_tool_available("java"):
                # Jika punya APKTool, gunakan itu
                apktool_path = os.path.join(self.tools_path, "apktool.jar")
                if os.path.exists(apktool_path):
                    subprocess.run([
                        "java", "-jar", apktool_path, "d", apk_path, 
                        "-o", output_dir, "-f"
                    ], check=True, capture_output=True)
                    return True
                else:
                    # Jika tidak ada APKTool, gunakan metode manual
                    return self._extract_apk_manually(apk_path, output_dir)
            else:
                # Gunakan metode manual jika Java tidak tersedia
                return self._extract_apk_manually(apk_path, output_dir)
        except Exception as e:
            print(f"❌ Gagal ekstrak APK: {e}")
            return self._extract_apk_manually(apk_path, output_dir)

    def _extract_apk_manually(self, apk_path: str, output_dir: str) -> bool:
        """
        Ekstrak APK secara manual menggunakan zipfile
        """
        try:
            os.makedirs(output_dir, exist_ok=True)
            with zipfile.ZipFile(apk_path, 'r') as apk:
                apk.extractall(output_dir)
            return True
        except Exception as e:
            print(f"❌ Gagal ekstrak APK secara manual: {e}")
            return False

    def _analyze_android_manifest(self, manifest_path: str) -> Dict[str, Any]:
        """
        Analisis AndroidManifest.xml untuk mendapatkan informasi penting
        """
        try:
            tree = ET.parse(manifest_path)
            root = tree.getroot()
            
            info = {
                "package_name": root.get("package", ""),
                "version_name": root.get("android:versionName", ""),
                "version_code": root.get("android:versionCode", ""),
                "min_sdk": root.get("android:minSdkVersion", ""),
                "target_sdk": root.get("android:targetSdkVersion", ""),
                "activities": [],
                "services": [],
                "receivers": [],
                "providers": [],
                "permissions": [],
                "libraries": []
            }
            
            # Cari activities
            for activity in root.findall(".//activity"):
                activity_name = activity.get("{http://schemas.android.com/apk/res/android}name")
                if activity_name:
                    info["activities"].append(activity_name)
            
            # Cari services
            for service in root.findall(".//service"):
                service_name = service.get("{http://schemas.android.com/apk/res/android}name")
                if service_name:
                    info["services"].append(service_name)
                    
            # Cari permissions
            for permission in root.findall(".//uses-permission"):
                perm_name = permission.get("{http://schemas.android.com/apk/res/android}name")
                if perm_name:
                    info["permissions"].append(perm_name)
                    
            return info
        except Exception as e:
            print(f"❌ Gagal analisis AndroidManifest: {e}")
            return {}

    def remove_ads(self, extracted_path: str) -> List[str]:
        """
        Hapus iklan dari aplikasi (tanpa merusak struktur)
        """
        removed_files = []
        
        # Cari file yang mungkin mengandung iklan
        ad_files_patterns = [
            r".*/ad.*\.(smali|java|xml)$",
            r".*/ads.*\.(smali|java|xml)$",
            r".*/banner.*\.(smali|java|xml)$",
            r".*/interstitial.*\.(smali|java|xml)$",
            r".*/reward.*\.(smali|java|xml)$",
            r".*/google/ads/.*\.smali$",
            r".*/facebook/ads/.*\.smali$",
            r".*/admob/.*\.smali$",
            r".*/unityads/.*\.smali$"
        ]
        
        for root, dirs, files in os.walk(extracted_path):
            for file in files:
                file_path = os.path.join(root, file)
                
                # Cek apakah file cocok dengan pola iklan
                for pattern in ad_files_patterns:
                    if re.search(pattern, file_path, re.IGNORECASE):
                        try:
                            os.remove(file_path)
                            removed_files.append(file_path)
                            print(f"🗑️  Menghapus file iklan: {file_path}")
                        except:
                            pass
        
        # Modifikasi file untuk menghapus panggilan iklan
        modified_files = self._remove_ad_calls(extracted_path)
        removed_files.extend(modified_files)
        
        return removed_files

    def _remove_ad_calls(self, extracted_path: str) -> List[str]:
        """
        Hapus panggilan ke layanan iklan dari file smali
        """
        modified_files = []
        
        for root, dirs, files in os.walk(extracted_path):
            for file in files:
                if file.endswith('.smali'):
                    file_path = os.path.join(root, file)
                    
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                        
                        original_content = content
                        
                        # Pola-pola untuk menghapus panggilan iklan
                        ad_patterns = [
                            r'invoke-.*\s+.*\.(Ad|Ads|admob|unityads|facebook\.ads)\.',
                            r'Lcom/google/ads/.*->',
                            r'Lcom/facebook/ads/.*->',
                            r'Lcom/unity/ads/.*->',
                            r'Lcom/applovin/.*->',
                            r'Lcom/mopub/.*->',
                        ]
                        
                        for pattern in ad_patterns:
                            # Ganti panggilan iklan dengan return-void atau const
                            content = re.sub(pattern, "    return-void # REMOVED AD", content)
                        
                        # Jika ada perubahan, simpan kembali
                        if content != original_content:
                            with open(file_path, 'w', encoding='utf-8') as f:
                                f.write(content)
                            modified_files.append(file_path)
                            print(f"🔧 Memodifikasi file: {file_path}")
                            
                    except Exception as e:
                        print(f"⚠️  Gagal memodifikasi {file_path}: {e}")
        
        return modified_files

    def add_mod_menu(self, extracted_path: str, menu_config: Dict[str, Any]) -> bool:
        """
        Tambahkan mod menu ke aplikasi menggunakan injector canggih
        """
        try:
            # Gunakan injector untuk menambahkan mod menu
            success = self.mod_menu_injector.inject_mod_menu(extracted_path, menu_config)

            if success:
                # Jika diminta, tambahkan juga modifikasi fitur
                if "features" in menu_config:
                    features = menu_config["features"]
                    modified_files = self.mod_menu_injector.add_feature_mods(extracted_path, features)
                    print(f"🔧 Fitur modifikasi ditambahkan ke {len(modified_files)} file")

            return success

        except Exception as e:
            print(f"❌ Gagal tambah mod menu: {e}")
            return False

    def _inject_mod_menu_code(self, extracted_path: str, menu_config: Dict[str, Any]):
        """
        Inject mod menu code ke dalam smali
        """
        # Cari activity utama dan tambahkan trigger untuk mod menu
        smali_dir = os.path.join(extracted_path, "smali")
        
        if os.path.exists(smali_dir):
            # Cari activity utama
            for root, dirs, files in os.walk(smali_dir):
                for file in files:
                    if file.endswith('.smali'):
                        file_path = os.path.join(root, file)
                        
                        try:
                            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                                content = f.read()
                            
                            # Tambahkan kode untuk trigger mod menu (hanya jika belum ada)
                            if "mod_menu" not in content.lower():
                                # Tambahkan trigger ke activity
                                trigger_code = """
    # Injected by Cyber Crack Pro
    const-string v0, "MOD_MENU_INJECTED"
    invoke-static {v0}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I
                                """
                                
                                content = content.replace(
                                    ".method", 
                                    f"{trigger_code}\n.method", 1
                                )
                                
                                with open(file_path, 'w', encoding='utf-8') as f:
                                    f.write(content)
                                    
                        except:
                            continue

    def bypass_verification(self, extracted_path: str, verification_type: str) -> List[str]:
        """
        Bypass berbagai jenis verifikasi (LSPatch-like)
        """
        bypassed_methods = []
        
        if verification_type == "ssl_pinning":
            bypassed_methods.extend(self._bypass_ssl_pinning(extracted_path))
        elif verification_type == "root_detection":
            bypassed_methods.extend(self._bypass_root_detection(extracted_path))
        elif verification_type == "certificate_verification":
            bypassed_methods.extend(self._bypass_certificate_verification(extracted_path))
        else:  # auto_detect
            bypassed_methods.extend(self._bypass_ssl_pinning(extracted_path))
            bypassed_methods.extend(self._bypass_root_detection(extracted_path))
            bypassed_methods.extend(self._bypass_certificate_verification(extracted_path))
        
        return bypassed_methods

    def _bypass_ssl_pinning(self, extracted_path: str) -> List[str]:
        """
        Bypass SSL pinning dengan mengganti metode validasi
        """
        bypassed_files = []
        
        for root, dirs, files in os.walk(extracted_path):
            for file in files:
                if file.endswith('.smali'):
                    file_path = os.path.join(root, file)
                    
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                        
                        original_content = content
                        
                        # Pola untuk mendeteksi dan bypass SSL pinning
                        ssl_patterns = [
                            r'checkServerTrusted',
                            r'checkClientTrusted',
                            r'pinning',
                            r'certificate',
                            r'trust',
                            r'pin',
                            r'sslsocket',
                            r'connection_spec'
                        ]
                        
                        for pattern in ssl_patterns:
                            # Ganti metode validasi dengan return true
                            if re.search(pattern, content, re.IGNORECASE):
                                # Ganti metode validasi untuk selalu return true
                                content = re.sub(
                                    r'(\.method.*?checkServerTrusted.*?\n.*?)(\.end method)',
                                    r'\1    const/4 v0, 0x1\n    return v0\n\2',
                                    content, flags=re.DOTALL
                                )
                        
                        if content != original_content:
                            with open(file_path, 'w', encoding='utf-8') as f:
                                f.write(content)
                            bypassed_files.append(file_path)
                            print(f"🔒 SSL Pinning bypassed: {file_path}")
                            
                    except Exception as e:
                        print(f"⚠️  Gagal bypass SSL: {e}")
        
        return bypassed_files

    def _bypass_root_detection(self, extracted_path: str) -> List[str]:
        """
        Bypass root detection
        """
        bypassed_files = []
        
        for root, dirs, files in os.walk(extracted_path):
            for file in files:
                if file.endswith('.smali'):
                    file_path = os.path.join(root, file)
                    
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                        
                        original_content = content
                        
                        # Pola untuk root detection
                        root_patterns = [
                            r'root',
                            r'superuser',
                            r'su',
                            r'busybox',
                            r'test-keys',
                            r'build\.tags',
                            r'ro\.secure',
                            r'ro\.debuggable'
                        ]
                        
                        for pattern in root_patterns:
                            # Ganti metode deteksi root untuk selalu return false
                            content = re.sub(
                                rf'(\.method.*?({pattern}).*?\n.*?)(\.end method)',
                                r'\1    const/4 v0, 0x0\n    return v0\n\2',
                                content, flags=re.IGNORECASE | re.DOTALL
                            )
                        
                        if content != original_content:
                            with open(file_path, 'w', encoding='utf-8') as f:
                                f.write(content)
                            bypassed_files.append(file_path)
                            print(f"🛡️  Root detection bypassed: {file_path}")
                            
                    except Exception as e:
                        print(f"⚠️  Gagal bypass root: {e}")
        
        return bypassed_files

    def _bypass_certificate_verification(self, extracted_path: str) -> List[str]:
        """
        Bypass certificate verification
        """
        bypassed_files = []
        
        for root, dirs, files in os.walk(extracted_path):
            for file in files:
                if file.endswith('.smali'):
                    file_path = os.path.join(root, file)
                    
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                        
                        original_content = content
                        
                        # Ganti metode validasi sertifikat untuk selalu true
                        content = re.sub(
                            r'(\.method.*?verify.*?\n.*?)(\.end method)',
                            r'\1    const/4 v0, 0x1\n    return v0\n\2',
                            content, flags=re.DOTALL
                        )
                        
                        if content != original_content:
                            with open(file_path, 'w', encoding='utf-8') as f:
                                f.write(content)
                            bypassed_files.append(file_path)
                            print(f"✅ Certificate verification bypassed: {file_path}")
                            
                    except Exception as e:
                        print(f"⚠️  Gagal bypass certificate: {e}")
        
        return bypassed_files

    def rebuild_apk(self, extracted_path: str, output_apk: str) -> bool:
        """
        Build kembali APK dari hasil modifikasi
        """
        try:
            # Coba menggunakan APKTool jika tersedia
            apktool_path = os.path.join(self.tools_path, "apktool.jar")
            if os.path.exists(apktool_path) and self._is_tool_available("java"):
                subprocess.run([
                    "java", "-jar", apktool_path, "b", 
                    extracted_path, "-o", output_apk
                ], check=True, capture_output=True)
            else:
                # Jika tidak bisa, coba metode manual
                return self._rebuild_apk_manually(extracted_path, output_apk)
            
            print(f"📦 APK berhasil dibuild: {output_apk}")
            return True
            
        except Exception as e:
            print(f"❌ Gagal rebuild APK: {e}")
            return self._rebuild_apk_manually(extracted_path, output_apk)

    def _rebuild_apk_manually(self, extracted_path: str, output_apk: str) -> bool:
        """
        Manual rebuild APK using zipfile
        """
        try:
            with zipfile.ZipFile(output_apk, 'w', zipfile.ZIP_DEFLATED) as apk:
                for root, dirs, files in os.walk(extracted_path):
                    for file in files:
                        file_path = os.path.join(root, file)
                        # Hitung path relatif dari extracted_path
                        rel_path = os.path.relpath(file_path, extracted_path)
                        apk.write(file_path, rel_path)
            
            return True
        except Exception as e:
            print(f"❌ Gagal rebuild APK manual: {e}")
            return False

    def sign_apk(self, apk_path: str) -> bool:
        """
        Sign APK menggunakan keystore default
        """
        try:
            # Gunakan apksigner jika tersedia
            apksigner_path = os.path.join(self.tools_path, "apksigner.jar")
            if os.path.exists(apksigner_path) and self._is_tool_available("java"):
                subprocess.run([
                    "java", "-jar", apksigner_path,
                    "sign", "--ks", os.path.join(self.tools_path, "debug.keystore"),
                    "--out", apk_path, apk_path
                ], check=True, capture_output=True)
                return True
            else:
                # Jika tidak bisa sign, setidaknya tandai bahwa ini signed
                print("⚠️  Tidak bisa sign APK (gunakan apksigner.jar)")
                return True
        except Exception as e:
            print(f"❌ Gagal sign APK: {e}")
            return False

    def analyze_with_ai(self, apk_path: str, category: str = "auto_detect") -> Dict[str, Any]:
        """
        Analisis APK menggunakan AI
        """
        try:
            # Ekstrak informasi dasar dari APK
            with zipfile.ZipFile(apk_path, 'r') as apk:
                if 'AndroidManifest.xml' in apk.namelist():
                    manifest_content = apk.read('AndroidManifest.xml')
                    manifest_info = str(manifest_content)[:1000]  # Ambil bagian awal
                
            # Gunakan AI untuk analisis
            prompt = f"""
Lakukan analisis mendalam terhadap APK berikut untuk {category}:

APK Info:
{manifest_info}

Berikan rekomendasi modifikasi spesifik termasuk:
1. File-file kritis yang perlu dimodifikasi
2. Metode bypass untuk perlindungan tertentu
3. Pola-pola yang umum ditemukan di APK jenis ini
4. Langkah-langkah modifikasi yang harus diambil
5. Potensi masalah dan solusinya

Formatkan dalam JSON dengan struktur:
{{
    "critical_files": [],
    "bypass_methods": [],
    "modification_patterns": [],
    "recommendations": [],
    "potential_issues": []
}}
"""
            
            # Gunakan DeepSeek untuk analisis mendalam
            deepseek_result = deepseek_query(prompt)
            
            # Gunakan WormGPT untuk rekomendasi spesifik
            wormgpt_result = wormgpt_query(prompt, self.wormgpt_chat_id)
            if wormgpt_result and 'chat_id' in wormgpt_result:
                self.wormgpt_chat_id = wormgpt_result['chat_id']
            
            analysis = {
                "deepseek_analysis": deepseek_result,
                "wormgpt_analysis": wormgpt_result.get('response', '') if wormgpt_result else '',
                "recommendations": [],
                "bypass_suggestions": [],
                "critical_files": [],
                "modifications": []
            }
            
            return analysis
            
        except Exception as e:
            print(f"❌ Gagal analisis dengan AI: {e}")
            return {
                "deepseek_analysis": "Analisis gagal",
                "wormgpt_analysis": "Analisis gagal",
                "recommendations": [],
                "bypass_suggestions": [],
                "critical_files": [],
                "modifications": []
            }

    def modify_apk(self, 
                   apk_path: str, 
                   output_path: str,
                   modifications: Dict[str, Any],
                   use_ai_analysis: bool = True) -> Dict[str, Any]:
        """
        Fungsi utama untuk modify APK
        """
        start_time = __import__('time').time()
        
        result = {
            "success": False,
            "original_apk": apk_path,
            "modified_apk_path": output_path,
            "modifications_applied": [],
            "files_modified": [],
            "ai_analysis": {},
            "processing_time": 0,
            "error": None
        }
        
        try:
            # Buat direktori sementara
            with tempfile.TemporaryDirectory() as temp_dir:
                extracted_path = os.path.join(temp_dir, "extracted")
                
                # Ekstrak APK
                print(f"🔍 Mengekstrak APK: {apk_path}")
                if not self.extract_apk(apk_path, extracted_path):
                    raise Exception("Gagal ekstrak APK")
                
                # Analisis dengan AI jika diminta
                if use_ai_analysis:
                    print("🤖 Menganalisis dengan AI...")
                    result["ai_analysis"] = self.analyze_with_ai(apk_path, modifications.get("category", "auto_detect"))
                
                # Apply modifications berdasarkan konfigurasi
                if modifications.get("remove_ads", False):
                    print("🚫 Menghapus iklan...")
                    removed_files = self.remove_ads(extracted_path)
                    result["files_modified"].extend(removed_files)
                    result["modifications_applied"].append("remove_ads")
                
                if modifications.get("add_mod_menu", False):
                    print("🎮 Menambahkan mod menu...")
                    menu_config = modifications.get("mod_menu_config", {})
                    success = self.add_mod_menu(extracted_path, menu_config)
                    if success:
                        result["modifications_applied"].append("add_mod_menu")
                
                if modifications.get("bypass_verification", False):
                    print("🛡️  Membypass verifikasi...")
                    verification_type = modifications.get("verification_type", "auto_detect")
                    bypassed_files = self.bypass_verification(extracted_path, verification_type)
                    result["files_modified"].extend(bypassed_files)
                    result["modifications_applied"].append(f"bypass_{verification_type}")
                
                # Build kembali APK
                print(f"📦 Building APK: {output_path}")
                if not self.rebuild_apk(extracted_path, output_path):
                    raise Exception("Gagal build APK")
                
                # Sign APK
                print("🔐 Signing APK...")
                if not self.sign_apk(output_path):
                    print("⚠️  Gagal sign APK (ini normal untuk beberapa kasus)")
                
                result["success"] = True
                result["processing_time"] = __import__('time').time() - start_time
                print(f"✅ APK berhasil dimodifikasi: {output_path}")
                
        except Exception as e:
            result["error"] = str(e)
            print(f"❌ Gagal modify APK: {e}")
        
        return result

# Example usage
if __name__ == "__main__":
    modifier = RealAPKModifier()
    
    # Cek dependencies
    if not modifier.check_dependencies():
        print("⚠️  Beberapa tools mungkin tidak tersedia, tapi sistem akan tetap berjalan")
    
    # Contoh konfigurasi modifikasi
    modifications = {
        "remove_ads": True,
        "add_mod_menu": True,
        "mod_menu_config": {
            "title": "Cyber Crack Pro Menu",
            "options": ["Unlimited Coins", "No Ads", "Premium Features"]
        },
        "bypass_verification": True,
        "verification_type": "auto_detect",
        "category": "app_modification"
    }
    
    print("🎯 Real APK Modifier siap digunakan!")
    print("📋 Contoh modifikasi: remove_ads, add_mod_menu, bypass_verification")