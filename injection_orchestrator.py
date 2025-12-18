"""
🎯 MAIN INJECTION ORCHESTRATOR
Sistem utama yang mengelola semua proses injeksi kode ke aplikasi Android
"""

import os
import time
import logging
from typing import Dict, List, Any, Tuple, Optional
from pathlib import Path
import tempfile
import shutil
import json
from datetime import datetime

# Import modul yang telah kita buat
from real_cracker.advanced_dex_injection import AdvancedDexInjectionSystem
from real_cracker.dex_injection_engine import DexInjectionEngine
from success_rate_optimizer import get_success_rate_optimizer
from quality_assurance import get_quality_assurance
from apk_analyzer import get_apk_analyzer
from insane_crack_orchestrator import get_insane_crack_orchestrator, INSANE_CRACK_MODES

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class InjectionOrchestrator:
    """
    Orkestrator utama untuk semua proses injeksi aplikasi
    """
    
    def __init__(self):
        self.advanced_system = AdvancedDexInjectionSystem()
        self.dex_engine = DexInjectionEngine()
        self.success_optimizer = get_success_rate_optimizer()
        self.quality_assurance = get_quality_assurance()
        self.apk_analyzer = get_apk_analyzer()  # Tambahkan analis APK
        self.insane_orchestrator = get_insane_crack_orchestrator()  # Tambahkan orkestrator gila

        # Konfigurasi injeksi default
        self.default_injection_configs = {
            "auth_bypass": {
                "injections": [
                    {
                        "type": "authentication",
                        "target": "auth|verify|check",
                        "code": "const/4 v0, 0x1\nreturn v0"  # return true
                    }
                ],
                "manifest_modifications": {
                    "remove_permissions": [
                        "android.permission.INTERNET",
                        "android.permission.ACCESS_NETWORK_STATE"
                    ]
                }
            },
            "billing_bypass": {
                "injections": [
                    {
                        "type": "billing",
                        "target": "billing|purchase|premium|subscription",
                        "code": "const/4 v0, 0x1\nreturn v0"  # return true
                    }
                ]
            },
            "ads_removal": {
                "injections": [
                    {
                        "type": "ads",
                        "target": "ads|banner|interstitial|rewarded",
                        "code": "const/4 v0, 0x0\nreturn v0"  # return false
                    }
                ]
            },
            "license_bypass": {
                "injections": [
                    {
                        "type": "license",
                        "target": "license|validate|verify",
                        "code": "const/4 v0, 0x1\nreturn v0"  # return true
                    }
                ]
            }
        }

        # Mode eksekusi (termasuk mode gila)
        self.execution_modes = {
            "standard": "Eksekusi standar dengan analisis dasar",
            "advanced": "Eksekusi lanjutan dengan analisis mendalam",
            "insane": "Eksekusi gila dengan semua teknik super canggih"
        }

        # Direktori kerja
        self.work_dir = "injection_work"
        self.results_dir = "injection_results"
        os.makedirs(self.work_dir, exist_ok=True)
        os.makedirs(self.results_dir, exist_ok=True)
    
    def get_injection_config(self, injection_type: str) -> Dict[str, Any]:
        """Dapatkan konfigurasi injeksi berdasarkan tipe"""
        return self.default_injection_configs.get(injection_type, {})
    
    def analyze_apk_for_injection(self, apk_path: str) -> Dict[str, Any]:
        """Analisis APK untuk menentukan titik injeksi yang memungkinkan"""
        # Gunakan analisis komprehensif dari APKAnalyzer
        comprehensive_analysis = self.apk_analyzer.perform_comprehensive_analysis(apk_path)

        # Konversi hasil analisis komprehensif ke format yang sesuai
        analysis_result = {
            "apk_path": apk_path,
            "analysis_time": time.time(),
            "comprehensive_analysis": comprehensive_analysis,
            "detected_features": comprehensive_analysis["features"]["detected_features"],
            "injection_opportunities": comprehensive_analysis["features"]["injection_opportunities"],
            "recommended_injections": comprehensive_analysis["recommended_injections"],
            "security_layers": comprehensive_analysis["security"]["detected_security_features"],
            "protection_mechanisms": comprehensive_analysis["security"]["detected_security_features"],
            "security_level": comprehensive_analysis["security"]["security_level"],
            "bypass_complexity": comprehensive_analysis["security"]["bypass_complexity"]
        }

        logger.info(f"🔍 APK analysis complete: {len(analysis_result['detected_features'])} features detected, "
                   f"{analysis_result['security_level']} security level")
        return analysis_result
    
    def apply_predefined_injection(self, apk_path: str, injection_type: str) -> Tuple[str, bool]:
        """Terapkan injeksi yang telah ditentukan sebelumnya"""
        config = self.get_injection_config(injection_type)
        if not config:
            logger.error(f"❌ No configuration found for injection type: {injection_type}")
            return "", False
        
        logger.info(f"🎯 Applying predefined injection: {injection_type}")
        return self.advanced_system.perform_advanced_injection(apk_path, config)
    
    def apply_custom_injection(self, apk_path: str, custom_config: Dict[str, Any]) -> Tuple[str, bool]:
        """Terapkan injeksi kustom"""
        logger.info("🎯 Applying custom injection")
        return self.advanced_system.perform_advanced_injection(apk_path, custom_config)
    
    def inject_with_optimization(self, apk_path: str, injection_config: Dict[str, Any]) -> Tuple[str, bool]:
        """Lakukan injeksi dengan optimasi tingkat keberhasilan"""
        logger.info("🚀 Starting injection with success rate optimization")
        
        # Dapatkan hasil injeksi dasar
        injected_apk, basic_success = self.advanced_system.perform_advanced_injection(apk_path, injection_config)
        
        if not basic_success:
            logger.error("❌ Basic injection failed")
            return "", False
        
        # Optimalkan tingkat keberhasilan
        with tempfile.TemporaryDirectory() as temp_extract_dir:
            # Ekstrak APK yang telah diinjeksi
            if self.advanced_system.extract_apk(injected_apk, temp_extract_dir):
                # Proses dengan optimizer tingkat keberhasilan
                optimized_results, quality_success = self.success_optimizer.process_with_high_success_rate(
                    apk_path, temp_extract_dir
                )
                
                if quality_success:
                    logger.info("✅ Injection optimized successfully")
                    return injected_apk, True
                else:
                    logger.warning("⚠️ Injection completed but quality could be improved")
                    return injected_apk, True
            else:
                logger.error("❌ Failed to extract injected APK for optimization")
                return injected_apk, True  # Kembalikan APK meskipun tanpa optimasi
    
    def perform_multi_stage_injection(self, apk_path: str, injection_types: List[str]) -> Tuple[str, bool]:
        """Lakukan injeksi multi-tahap"""
        logger.info(f"🚀 Starting multi-stage injection for types: {injection_types}")
        
        current_apk = apk_path
        success = True
        
        for injection_type in injection_types:
            logger.info(f"🔄 Stage {injection_types.index(injection_type) + 1}: Applying {injection_type}")
            
            # Terapkan injeksi
            result_apk, stage_success = self.apply_predefined_injection(current_apk, injection_type)
            
            if stage_success:
                current_apk = result_apk
                logger.info(f"✅ Stage {injection_types.index(injection_type) + 1} completed: {injection_type}")
            else:
                logger.error(f"❌ Stage {injection_types.index(injection_type) + 1} failed: {injection_type}")
                success = False
                break
        
        # Lakukan validasi akhir
        if success:
            final_validation = self.quality_assurance.evaluate_quality(current_apk, os.path.dirname(current_apk))
            if final_validation.success_rate >= self.quality_assurance.quality_threshold:
                logger.info(f"🎯 Multi-stage injection completed successfully with quality: {final_validation.success_rate:.2f}%")
                return current_apk, True
            else:
                logger.warning(f"⚠️ Multi-stage injection completed but quality is low: {final_validation.success_rate:.2f}%")
                return current_apk, True
        else:
            logger.error("❌ Multi-stage injection failed")
            return "", False
    
    def create_injection_report(self, original_apk: str, result_apk: str, 
                              injection_config: Dict[str, Any], analysis: Dict[str, Any]) -> str:
        """Buat laporan detil tentang proses injeksi"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "original_apk": original_apk,
            "result_apk": result_apk,
            "injection_config": injection_config,
            "analysis": analysis,
            "file_sizes": {
                "original": os.path.getsize(original_apk) if os.path.exists(original_apk) else 0,
                "result": os.path.getsize(result_apk) if os.path.exists(result_apk) else 0
            },
            "summary": {
                "injections_applied": len(injection_config.get("injections", [])),
                "features_detected": len(analysis.get("detected_features", [])),
                "opportunities_found": len(analysis.get("injection_opportunities", []))
            }
        }
        
        # Simpan laporan
        report_path = result_apk.replace(".apk", "_injection_report.json")
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        logger.info(f"📋 Injection report saved: {report_path}")
        return report_path
    
    def execute_injection(self, apk_path: str, injection_types: List[str] = None,
                         custom_config: Dict[str, Any] = None,
                         execution_mode: str = "standard") -> Tuple[Dict[str, Any], bool]:
        """
        Eksekusi utama injeksi aplikasi
        execution_mode: "standard", "advanced", atau "insane"
        Mengembalikan (result_dict, success_flag)
        """
        start_time = time.time()
        logger.info(f"🚀 Starting application injection for: {apk_path} in {execution_mode} mode")

        if execution_mode == "insane":
            # Gunakan orkestrator gila untuk mode paling ekstrem
            logger.info("🎪 Using INSANE mode - maximum overkill approach")
            return self._execute_insane_crack(apk_path)

        # LANGKAH 1: ANALISIS TERLEBIH DAHULU (untuk mode standard dan advanced)
        logger.info("🔍 Step 1: Performing APK analysis")
        analysis = self.analyze_apk_for_injection(apk_path)

        # Perbarui tipe injeksi berdasarkan rekomendasi jika tidak ditentukan
        if not injection_types and not custom_config:
            injection_types = analysis["recommended_injections"] or ["auth_bypass"]
            logger.info(f"💡 Using recommended injection types: {injection_types}")

        # Tentukan konfigurasi injeksi berdasarkan analisis
        if custom_config:
            injection_config = custom_config
        elif injection_types:
            # Gabungkan beberapa konfigurasi jika ada banyak tipe
            injection_config = {"injections": [], "manifest_modifications": {}}
            for inj_type in injection_types:
                # Periksa apakah tipe injeksi perlu dimodifikasi berdasarkan tingkat keamanan
                adjusted_type = inj_type
                if analysis["security_level"] == "high" and not inj_type.endswith("_stealth"):
                    adjusted_type = f"{inj_type}_stealth"  # Gunakan pendekatan stealth untuk keamanan tinggi

                config = self.get_injection_config(adjusted_type.replace("_stealth", ""))
                injection_config["injections"].extend(config.get("injections", []))

                # Gabungkan modifikasi manifest
                if "manifest_modifications" in config:
                    for key, value in config["manifest_modifications"].items():
                        if key not in injection_config["manifest_modifications"]:
                            injection_config["manifest_modifications"][key] = value
                        elif isinstance(value, list):
                            injection_config["manifest_modifications"][key].extend(value)
        else:
            # Jika tidak ada konfigurasi spesifik, gunakan yang direkomendasikan
            injection_config = self.get_injection_config("auth_bypass")  # default

        logger.info(f"⚙️ Step 2: Configuring injection with {len(injection_config['injections'])} injection points")

        # LANGKAH 3: EKSEKUSI INJEKSI
        logger.info("💉 Step 3: Executing injection")
        result_apk, success = self.inject_with_optimization(apk_path, injection_config)

        if success:
            # Buat laporan
            report_path = self.create_injection_report(apk_path, result_apk, injection_config, analysis)

            # Validasi hasil injeksi
            validation_result = self.advanced_system.validate_injected_apk(result_apk)

            # Hitung metrik akhir
            final_results = {
                "original_apk": apk_path,
                "result_apk": result_apk,
                "success": True,
                "processing_time": time.time() - start_time,
                "analysis_time": analysis["analysis_time"],
                "injection_types": injection_types,
                "analysis": analysis,
                "injection_config": injection_config,
                "report_path": report_path,
                "validation_result": validation_result,
                "execution_mode": execution_mode,
                "file_sizes": {
                    "original": os.path.getsize(apk_path),
                    "result": os.path.getsize(result_apk)
                }
            }

            logger.info(f"🎯 Injection completed successfully in {final_results['processing_time']:.2f}s")
            logger.info(f"📦 Result APK: {result_apk}")
            logger.info(f"📊 Analysis showed: {len(analysis['detected_features'])} features, {analysis['security_level']} security")

            return final_results, True
        else:
            logger.error("❌ Injection process failed")
            return {
                "original_apk": apk_path,
                "success": False,
                "error": "Injection process failed",
                "analysis": analysis,
                "processing_time": time.time() - start_time,
                "execution_mode": execution_mode
            }, False

    def _execute_insane_crack(self, apk_path: str) -> Tuple[Dict[str, Any], bool]:
        """Eksekusi mode gila dengan orkestrator gila"""
        logger.info("🎪 Executing INSANE CRACK mode")

        # Gunakan orkestrator gila
        insane_result, success = self.insane_orchestrator.insane_crack_process(apk_path, "maximum_overkill")

        if success:
            # Konversi hasil untuk konsistensi dengan fungsi lain
            final_results = {
                "original_apk": apk_path,
                "result_apk": insane_result["result_apk"],
                "success": True,
                "processing_time": insane_result["total_processing_time"],
                "analysis_time": insane_result["analysis_phase_time"],
                "injection_types": ["insane_crack"],
                "analysis": insane_result["insane_analysis"],
                "injection_config": {"method": "insane_crack", "mode": "maximum_overkill"},
                "report_path": insane_result["insane_report"],
                "validation_result": insane_result["execution_result"]["validation_result"],
                "execution_mode": "insane",
                "bypass_confidence": insane_result["overall_success_score"],
                "file_sizes": {
                    "original": os.path.getsize(apk_path),
                    "result": os.path.getsize(insane_result["result_apk"]) if os.path.exists(insane_result["result_apk"]) else 0
                },
                "insane_details": {
                    "crack_mode_used": insane_result["crack_mode_used"],
                    "techniques_used": insane_result["techniques_used"],
                    "stealth_applied": insane_result["stealth_applied"],
                    "threat_level_handled": insane_result["insane_analysis"]["overall_threat_level"]
                }
            }

            logger.info(f"🎪 INSANE CRACK completed with confidence: {final_results['bypass_confidence']:.2f}")
            return final_results, True
        else:
            logger.error("❌ INSANE CRACK failed")
            return {
                "original_apk": apk_path,
                "success": False,
                "error": "Insane crack process failed",
                "execution_mode": "insane",
                "processing_time": time.time() - insane_result.get("total_processing_time", 0) if 'insane_result' in locals() else 0
            }, False
    
    def execute_batch_injection(self, apk_paths: List[str], injection_types: List[str] = None,
                              custom_config: Dict[str, Any] = None) -> Dict[str, Any]:
        """Eksekusi injeksi batch untuk banyak APK"""
        results = {
            "processed_count": len(apk_paths),
            "successful_count": 0,
            "failed_count": 0,
            "results": [],
            "batch_processing_time": 0
        }
        
        start_time = time.time()
        
        for i, apk_path in enumerate(apk_paths):
            logger.info(f"📦 Processing APK {i+1}/{len(apk_paths)}: {os.path.basename(apk_path)}")
            
            result, success = self.execute_injection(apk_path, injection_types, custom_config)
            
            results["results"].append(result)
            
            if success:
                results["successful_count"] += 1
            else:
                results["failed_count"] += 1
        
        results["batch_processing_time"] = time.time() - start_time
        
        logger.info(f"📊 Batch injection summary: {results['successful_count']} success, {results['failed_count']} failed")
        return results


# Fungsi helper untuk integrasi sistem utama
def get_injection_orchestrator() -> InjectionOrchestrator:
    """Fungsi helper untuk mendapatkan instance InjectionOrchestrator"""
    return InjectionOrchestrator()


# Konfigurasi injeksi lanjutan
ADVANCED_INJECTION_CONFIGS = {
    "complete_crack": {
        "description": "Injeksi lengkap: bypass otentikasi, pembayaran, lisensi, dan iklan",
        "injection_types": ["auth_bypass", "billing_bypass", "license_bypass", "ads_removal"]
    },
    "premium_unlock": {
        "description": "Buka semua fitur premium",
        "injection_types": ["billing_bypass", "license_bypass"]
    },
    "security_bypass": {
        "description": "Bypass mekanisme keamanan",
        "injection_types": ["auth_bypass", "license_bypass"]
    },
    "game_mod": {
        "description": "Modifikasi game (koin tak terbatas, fitur premium)",
        "injection_types": ["billing_bypass", "auth_bypass"]
    }
}


if __name__ == "__main__":
    import time
    
    # Inisialisasi orkestrator
    orchestrator = get_injection_orchestrator()
    
    # Simulasi APK
    sample_apk = "temp_sample.apk"
    if not os.path.exists(sample_apk):
        with open(sample_apk, 'w') as f:
            f.write("dummy apk content")
    
    print("🚀 Testing Main Injection Orchestrator...")
    
    # Uji injeksi single
    print("\n1. Testing single injection...")
    result, success = orchestrator.execute_injection(
        sample_apk, 
        injection_types=["auth_bypass", "billing_bypass"]
    )
    
    if success:
        print(f"✅ Single injection successful!")
        print(f"   Original: {result['original_apk']}")
        print(f"   Result: {result['result_apk']}")
        print(f"   Time: {result['processing_time']:.2f}s")
    else:
        print("❌ Single injection failed!")
    
    # Uji injeksi multi-stage
    print("\n2. Testing multi-stage injection...")
    result2, success2 = orchestrator.execute_injection(
        sample_apk,
        injection_types=["auth_bypass", "billing_bypass", "ads_removal"]
    )
    
    if success2:
        print(f"✅ Multi-stage injection successful!")
        print(f"   Result: {result2['result_apk']}")
    else:
        print("❌ Multi-stage injection failed!")
    
    # Uji konfigurasi lanjutan
    print("\n3. Testing advanced configuration...")
    advanced_config = ADVANCED_INJECTION_CONFIGS["complete_crack"]
    result3, success3 = orchestrator.execute_injection(
        sample_apk,
        injection_types=advanced_config["injection_types"]
    )
    
    if success3:
        print(f"✅ Advanced injection successful!")
        print(f"   Configuration: {advanced_config['description']}")
        print(f"   Result: {result3['result_apk']}")
    else:
        print("❌ Advanced injection failed!")
    
    print("\n🎯 Main Injection Orchestrator test completed!")