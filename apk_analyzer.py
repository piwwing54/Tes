"""
🎯 APK ANALYZER
Sistem analisis mendalam sebelum eksekusi injeksi
"""

import os
import zipfile
import logging
import re
from typing import Dict, List, Any, Tuple, Optional
from pathlib import Path
import tempfile
import json

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class APKAnalyzer:
    """
    Sistem analisis APK untuk mengidentifikasi fitur dan titik injeksi sebelum eksekusi
    """
    
    def __init__(self):
        self.analysis_cache = {}
        self.security_indicators = {
            "root_detection": ["root", "su", "Superuser", "xbin", "sbin", "magisk"],
            "emulator_detection": ["emulator", "qemu", "generic", "sdk", "Android SDK"],
            "ssl_pinning": ["pinning", "certificate", "trustmanager", "networksecurityconfig"],
            "debug_detection": ["debug", "debuggable", "BuildConfig.DEBUG"],
            "hooking_detection": ["xposed", "substrate", "frida", "hook"],
            "tamper_detection": ["integrity", "signature", "verify", "checksum"]
        }
        
        self.feature_indicators = {
            "authentication": ["auth", "login", "verify", "validate", "credential", "session"],
            "billing": ["billing", "purchase", "premium", "subscription", "payment", "iap", "buy"],
            "ads": ["admob", "adview", "banner", "interstitial", "rewarded", "ads"],
            "license": ["license", "check", "validate", "licensing", "verify", "auth"]
        }
    
    def analyze_apk_structure(self, apk_path: str) -> Dict[str, Any]:
        """Analisis struktur dasar APK"""
        analysis_result = {
            "structure": {
                "files": [],
                "directories": [],
                "dex_files": [],
                "manifest_exists": False,
                "resources_exists": False,
                "assets_exists": False
            },
            "metadata": {
                "package_name": "",
                "version_code": "",
                "version_name": "",
                "min_sdk": "",
                "target_sdk": "",
                "permissions": []
            }
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                all_files = apk.namelist()
                
                for file_path in all_files:
                    analysis_result["structure"]["files"].append(file_path)
                    
                    # Identifikasi direktori
                    dir_path = os.path.dirname(file_path)
                    if dir_path and dir_path not in analysis_result["structure"]["directories"]:
                        analysis_result["structure"]["directories"].append(dir_path)
                    
                    # Identifikasi file DEX
                    if file_path.endswith('.dex'):
                        analysis_result["structure"]["dex_files"].append(file_path)
                    
                    # Cek keberadaan file penting
                    if file_path == "AndroidManifest.xml":
                        analysis_result["structure"]["manifest_exists"] = True
                    elif file_path.startswith("res/"):
                        analysis_result["structure"]["resources_exists"] = True
                    elif file_path.startswith("assets/"):
                        analysis_result["structure"]["assets_exists"] = True
            
            logger.info(f"✅ APK structure analysis complete: {len(analysis_result['structure']['files'])} files")
            return analysis_result
            
        except Exception as e:
            logger.error(f"❌ APK structure analysis failed: {str(e)}")
            return analysis_result
    
    def analyze_android_manifest(self, apk_path: str) -> Dict[str, Any]:
        """Analisis Android Manifest untuk metadata dan konfigurasi"""
        manifest_analysis = {
            "package_name": "",
            "version_code": "",
            "version_name": "",
            "min_sdk": "",
            "target_sdk": "",
            "permissions": [],
            "activities": [],
            "services": [],
            "receivers": [],
            "uses_features": [],
            "application_info": {
                "debuggable": False,
                "allow_backup": False,
                "supports_rtl": False
            }
        }
        
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                if "AndroidManifest.xml" not in apk.namelist():
                    logger.warning("⚠️ AndroidManifest.xml not found")
                    return manifest_analysis
                
                manifest_content = apk.read("AndroidManifest.xml").decode('utf-8', errors='ignore')
                
                # Ekstrak informasi penting menggunakan regex
                # Perhatian: Dalam implementasi nyata, gunakan parser XML yang benar
                
                # Package name
                package_match = re.search(r'package="([^"]+)"', manifest_content)
                if package_match:
                    manifest_analysis["package_name"] = package_match.group(1)
                
                # Version info
                version_code = re.search(r'versionCode="([^"]+)"', manifest_content)
                if version_code:
                    manifest_analysis["version_code"] = version_code.group(1)
                
                version_name = re.search(r'versionName="([^"]+)"', manifest_content)
                if version_name:
                    manifest_analysis["version_name"] = version_name.group(1)
                
                # SDK info
                min_sdk = re.search(r'minSdkVersion="([^"]+)"', manifest_content)
                if min_sdk:
                    manifest_analysis["min_sdk"] = min_sdk.group(1)
                
                target_sdk = re.search(r'targetSdkVersion="([^"]+)"', manifest_content)
                if target_sdk:
                    manifest_analysis["target_sdk"] = target_sdk.group(1)
                
                # Permissions
                permission_pattern = r'uses-permission[^>]+android:name="([^"]+)"'
                permissions = re.findall(permission_pattern, manifest_content)
                manifest_analysis["permissions"] = permissions
                
                # Activities, services, receivers
                manifest_analysis["activities"] = re.findall(r'<activity[^>]+android:name="([^"]+)"', manifest_content)
                manifest_analysis["services"] = re.findall(r'<service[^>]+android:name="([^"]+)"', manifest_content)
                manifest_analysis["receivers"] = re.findall(r'<receiver[^>]+android:name="([^"]+)"', manifest_content)
                
                # Application flags
                manifest_analysis["application_info"]["debuggable"] = 'android:debuggable="true"' in manifest_content
                manifest_analysis["application_info"]["allow_backup"] = 'android:allowBackup="true"' in manifest_content
                manifest_analysis["application_info"]["supports_rtl"] = 'android:supportsRtl="true"' in manifest_content
                
            logger.info(f"✅ Manifest analysis complete: {manifest_analysis['package_name']}")
            return manifest_analysis
            
        except Exception as e:
            logger.error(f"❌ Manifest analysis failed: {str(e)}")
            return manifest_analysis
    
    def analyze_dex_files(self, apk_path: str) -> Dict[str, Any]:
        """Analisis file DEX untuk mengidentifikasi metode dan kelas"""
        dex_analysis = {
            "dex_files": [],
            "classes": [],
            "methods": [],
            "strings": [],
            "potential_targets": {
                "auth_methods": [],
                "billing_methods": [],
                "security_methods": [],
                "ad_methods": [],
                "license_methods": []
            }
        }
        
        try:
            # Dalam implementasi nyata, kita akan mengekstrak dan menganalisis file DEX
            # Untuk simulasi, kita ekstrak dan cari pola tertentu
            
            with tempfile.TemporaryDirectory() as temp_dir:
                with zipfile.ZipFile(apk_path, 'r') as apk:
                    # Ekstrak file DEX ke direktori sementara
                    dex_files = [f for f in apk.namelist() if f.endswith('.dex')]
                    
                    for dex_file in dex_files:
                        # Simulasi analisis DEX
                        dex_info = {
                            "name": dex_file,
                            "size": apk.getinfo(dex_file).file_size,
                            "classes_count": 0,
                            "methods_count": 0
                        }
                        
                        # Baca konten file (dalam implementasi nyata, ini akan berupa bytecode DEX)
                        dex_content = apk.read(dex_file).decode('utf-8', errors='ignore')
                        
                        # Cari string dan metode yang menarik
                        for feature, indicators in self.feature_indicators.items():
                            for indicator in indicators:
                                if indicator.lower() in dex_content.lower():
                                    # Temukan konteks sekitar indikator
                                    matches = re.finditer(f'(.{{0,50}}{re.escape(indicator)}.{{0,50}})', dex_content, re.IGNORECASE)
                                    for match in matches:
                                        dex_analysis["potential_targets"][f"{feature}_methods"].append({
                                            "method_context": match.group(1),
                                            "indicator": indicator,
                                            "dex_file": dex_file
                                        })
                        
                        # Cari indikator keamanan
                        for security_type, indicators in self.security_indicators.items():
                            for indicator in indicators:
                                if indicator.lower() in dex_content.lower():
                                    matches = re.finditer(f'(.{{0,50}}{re.escape(indicator)}.{{0,50}})', dex_content, re.IGNORECASE)
                                    for match in matches:
                                        dex_analysis["potential_targets"]["security_methods"].append({
                                            "method_context": match.group(1),
                                            "indicator": indicator,
                                            "type": security_type,
                                            "dex_file": dex_file
                                        })
                        
                        dex_analysis["dex_files"].append(dex_info)
            
            logger.info(f"✅ DEX analysis complete: {len(dex_analysis['dex_files'])} DEX files analyzed")
            return dex_analysis
            
        except Exception as e:
            logger.error(f"❌ DEX analysis failed: {str(e)}")
            return dex_analysis
    
    def analyze_security_features(self, manifest_analysis: Dict[str, Any], 
                                dex_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Analisis fitur keamanan berdasarkan manifest dan DEX"""
        security_analysis = {
            "security_level": "unknown",
            "detected_security_features": [],
            "bypass_complexity": "medium",
            "recommended_approach": "standard_injection"
        }
        
        # Analisis dari manifest
        app_info = manifest_analysis.get("application_info", {})
        if app_info.get("debuggable", False):
            security_analysis["detected_security_features"].append("debuggable_enabled")
        
        # Analisis dari DEX
        security_methods = dex_analysis["potential_targets"]["security_methods"]
        if security_methods:
            security_analysis["detected_security_features"].extend([
                method["type"] for method in security_methods
            ])
        
        # Tentukan tingkat keamanan
        security_count = len(security_analysis["detected_security_features"])
        if security_count == 0:
            security_analysis["security_level"] = "low"
            security_analysis["bypass_complexity"] = "low"
            security_analysis["recommended_approach"] = "simple_injection"
        elif security_count <= 3:
            security_analysis["security_level"] = "medium"
            security_analysis["bypass_complexity"] = "medium"
            security_analysis["recommended_approach"] = "standard_injection"
        else:
            security_analysis["security_level"] = "high"
            security_analysis["bypass_complexity"] = "high"
            security_analysis["recommended_approach"] = "advanced_injection"
        
        logger.info(f"✅ Security analysis complete: {security_analysis['security_level']} security level")
        return security_analysis
    
    def analyze_features(self, dex_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Analisis fitur aplikasi yang bisa dimodifikasi"""
        feature_analysis = {
            "detected_features": [],
            "available_bypasses": [],
            "injection_opportunities": 0
        }
        
        for feature_type, methods in dex_analysis["potential_targets"].items():
            if methods and not feature_type == "security_methods":  # Exclude security methods from features
                feature_name = feature_type.replace("_methods", "")
                feature_analysis["detected_features"].append(feature_name)
                feature_analysis["available_bypasses"].append(feature_name)
                feature_analysis["injection_opportunities"] += len(methods)
        
        logger.info(f"✅ Feature analysis complete: {len(feature_analysis['detected_features'])} features detected")
        return feature_analysis
    
    def perform_comprehensive_analysis(self, apk_path: str) -> Dict[str, Any]:
        """Lakukan analisis menyeluruh terhadap APK"""
        start_time = time.time()
        logger.info(f"🔍 Starting comprehensive APK analysis: {apk_path}")
        
        # Analisis struktur
        structure_analysis = self.analyze_apk_structure(apk_path)
        
        # Analisis manifest
        manifest_analysis = self.analyze_android_manifest(apk_path)
        
        # Analisis DEX
        dex_analysis = self.analyze_dex_files(apk_path)
        
        # Analisis keamanan
        security_analysis = self.analyze_security_features(manifest_analysis, dex_analysis)
        
        # Analisis fitur
        feature_analysis = self.analyze_features(dex_analysis)
        
        # Gabungkan semua hasil
        comprehensive_analysis = {
            "timestamp": time.time(),
            "apk_path": apk_path,
            "file_size": os.path.getsize(apk_path),
            "structure": structure_analysis,
            "manifest": manifest_analysis,
            "dex": dex_analysis,
            "security": security_analysis,
            "features": feature_analysis,
            "analysis_time": time.time() - start_time,
            "recommended_injections": self._recommend_injections(feature_analysis, security_analysis)
        }
        
        # Tambahkan ke cache
        self.analysis_cache[apk_path] = comprehensive_analysis
        
        logger.info(f"🎯 Comprehensive analysis completed in {comprehensive_analysis['analysis_time']:.2f}s")
        return comprehensive_analysis
    
    def _recommend_injections(self, feature_analysis: Dict[str, Any], 
                            security_analysis: Dict[str, Any]) -> List[str]:
        """Rekomendasikan jenis injeksi berdasarkan analisis"""
        recommendations = []
        
        # Rekomendasikan berdasarkan fitur yang terdeteksi
        for feature in feature_analysis["available_bypasses"]:
            if feature in ["auth", "billing", "license", "ads"]:
                recommendations.append(f"{feature}_bypass")
        
        # Sesuaikan dengan tingkat keamanan
        security_level = security_analysis["security_level"]
        if security_level == "high":
            # Untuk keamanan tinggi, rekomendasikan pendekatan yang lebih hati-hati
            recommendations = [rec + "_stealth" for rec in recommendations]
        
        logger.info(f"💡 Recommended injections: {recommendations}")
        return recommendations if recommendations else ["auth_bypass", "billing_bypass"]  # default
    
    def get_analysis_report(self, apk_path: str) -> str:
        """Buat laporan analisis dalam format JSON"""
        if apk_path not in self.analysis_cache:
            logger.error(f"❌ No analysis found for {apk_path}")
            return ""
        
        analysis = self.analysis_cache[apk_path]
        report_path = apk_path.replace(".apk", "_analysis_report.json")
        
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(analysis, f, indent=2, ensure_ascii=False)
        
        logger.info(f"📋 Analysis report saved: {report_path}")
        return report_path


# Fungsi helper untuk integrasi
def get_apk_analyzer() -> APKAnalyzer:
    """Fungsi helper untuk mendapatkan instance APKAnalyzer"""
    return APKAnalyzer()


if __name__ == "__main__":
    import time
    
    # Contoh penggunaan
    analyzer = get_apk_analyzer()
    
    # Simulasi path APK
    sample_apk = "temp_sample.apk"
    if not os.path.exists(sample_apk):
        with open(sample_apk, 'w') as f:
            f.write("dummy apk content")
    
    print("🔍 Testing APK Analyzer...")
    
    # Jalankan analisis menyeluruh
    analysis = analyzer.perform_comprehensive_analysis(sample_apk)
    
    print(f"✅ Analysis complete!")
    print(f"📊 Detected features: {analysis['features']['detected_features']}")
    print(f"🛡️ Security level: {analysis['security']['security_level']}")
    print(f"💡 Recommended injections: {analysis['recommended_injections']}")
    print(f"⏱️ Analysis time: {analysis['analysis_time']:.2f}s")
    
    # Buat laporan
    report_path = analyzer.get_analysis_report(sample_apk)
    print(f"📋 Report saved: {report_path}")
    
    print("🎯 APK Analyzer test completed!")