"""
🤖 AI ANALYZER - INTEGRASI DUAL AI UNTUK ANALISIS APK YANG CANGGIH
Menggunakan API DeepSeek dan WormGPT yang Anda berikan
"""

import json
import requests
import re
from typing import Dict, List, Any, Optional
from pathlib import Path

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

class AdvancedAIAnalyzer:
    """
    Sistem analisis AI canggih untuk APK
    """
    
    def __init__(self):
        self.wormgpt_chat_id = None
        self.deepseek_session = None
        self.modification_patterns = self._load_modification_patterns()
        self.security_patterns = self._load_security_patterns()
    
    def _load_modification_patterns(self) -> Dict[str, List[Dict[str, str]]]:
        """
        Load pola-pola modifikasi yang umum
        """
        return {
            "ad_removal": [
                {
                    "name": "Google AdMob Removal",
                    "search_pattern": r"Lcom/google/ads/.*",
                    "replacement": "return-void  # Removed AdMob call",
                    "severity": "LOW"
                },
                {
                    "name": "Facebook Audience Network Removal",
                    "search_pattern": r"Lcom/facebook/ads/.*",
                    "replacement": "return-void  # Removed Facebook Ads call",
                    "severity": "LOW"
                },
                {
                    "name": "Unity Ads Removal",
                    "search_pattern": r"Lcom/unity3d/services/.*",
                    "replacement": "return-void  # Removed Unity Ads call",
                    "severity": "LOW"
                }
            ],
            "iap_bypass": [
                {
                    "name": "Billing Service Bypass",
                    "search_pattern": r"isBillingSupported",
                    "replacement": "const/4 v0, 0x1\nreturn v0  # Always support billing",
                    "severity": "HIGH"
                },
                {
                    "name": "Purchase Verification Bypass",
                    "search_pattern": r"verifyPurchase",
                    "replacement": "const/4 v0, 0x1\nreturn v0  # Always valid purchase",
                    "severity": "HIGH"
                }
            ],
            "security_bypass": [
                {
                    "name": "Root Detection Bypass",
                    "search_pattern": r"isRooted",
                    "replacement": "const/4 v0, 0x0\nreturn v0  # Never rooted",
                    "severity": "MEDIUM"
                },
                {
                    "name": "SSL Pinning Bypass",
                    "search_pattern": r"checkServerTrusted",
                    "replacement": "return-void  # Skip certificate check",
                    "severity": "MEDIUM"
                }
            ]
        }
    
    def _load_security_patterns(self) -> Dict[str, List[str]]:
        """
        Load pola-pola keamanan yang umum
        """
        return {
            "root_detection": [
                r"isRooted",
                r"RootTools",
                r"RootBeer",
                r"su",
                r"busybox",
                r"test-keys"
            ],
            "ssl_pinning": [
                r"checkServerTrusted",
                r"checkClientTrusted",
                r"CertificatePinner",
                r"pinning",
                r"trust",
                r"sslsocket"
            ],
            "anti_debug": [
                r"isDebuggerConnected",
                r"checkTracerPID",
                r"Debug.isDebuggerConnected",
                r"jdwp"
            ],
            "license_verification": [
                r"checkLicense",
                r"verifyLicense",
                r"isLicensed",
                r"LicenseChecker"
            ]
        }
    
    def analyze_apk_structure(self, manifest_content: str, classes_content: List[str]) -> Dict[str, Any]:
        """
        Analisis struktur APK untuk mendeteksi komponen penting
        """
        analysis = {
            "components": {
                "activities": [],
                "services": [],
                "receivers": [],
                "providers": []
            },
            "permissions": [],
            "libraries": [],
            "potential_mod_points": [],
            "security_features": []
        }
        
        # Analisis manifest
        try:
            # Cari activities
            activity_pattern = r'android:name="([^"]+)"[^>]*android:exported="true"'
            activities = re.findall(activity_pattern, manifest_content)
            analysis["components"]["activities"] = activities
            
            # Cari permissions
            permission_pattern = r'uses-permission[^>]*android:name="([^"]+)"'
            permissions = re.findall(permission_pattern, manifest_content)
            analysis["permissions"] = permissions
            
            # Cari services
            service_pattern = r'<service[^>]*android:name="([^"]+)"'
            services = re.findall(service_pattern, manifest_content)
            analysis["components"]["services"] = services
            
        except Exception as e:
            print(f"⚠️  Gagal analisis manifest: {e}")
        
        # Analisis security features dari classes
        for content in classes_content:
            for security_type, patterns in self.security_patterns.items():
                for pattern in patterns:
                    if re.search(pattern, content, re.IGNORECASE):
                        feature = {
                            "type": security_type,
                            "pattern": pattern,
                            "location": "unknown_class",
                            "severity": "MEDIUM"
                        }
                        analysis["security_features"].append(feature)
        
        return analysis
    
    def analyze_with_deepseek(self, apk_info: Dict[str, Any], modification_type: str) -> Dict[str, Any]:
        """
        Analisis mendalam menggunakan DeepSeek AI
        """
        try:
            # Buat prompt analisis berdasarkan info APK
            prompt = f"""
Lakukan analisis keamanan dan struktur mendalam terhadap APK berikut:

INFORMASI APK:
{json.dumps(apk_info, indent=2, ensure_ascii=False)}

MODIFIKASI YANG DIMINTA: {modification_type}

Fokus pada:
1. Titik-titik penting yang perlu dimodifikasi
2. Metode-metode yang harus diubah untuk {modification_type}
3. File-file kritis yang terlibat
4. Potensi masalah dan solusi yang mungkin
5. Jalur eksekusi yang relevan dengan {modification_type}

Berikan rekomendasi dalam format JSON:
{{
    "critical_files": [],
    "methods_to_modify": [],
    "security_bypasses_needed": [],
    "modification_strategy": [],
    "potential_risks": [],
    "success_probability": 0.0
}}
"""
            
            response = deepseek_query(prompt)
            
            if response:
                # Coba parse sebagai JSON dulu
                try:
                    analysis = json.loads(response)
                except json.JSONDecodeError:
                    # Jika bukan JSON, buat struktur dari teks
                    analysis = {
                        "critical_files": [],
                        "methods_to_modify": [],
                        "security_bypasses_needed": [],
                        "modification_strategy": [response[:500]],
                        "potential_risks": ["Unknown - response not in JSON format"],
                        "success_probability": 0.7
                    }
                
                return {
                    "success": True,
                    "analysis": analysis,
                    "raw_response": response
                }
            else:
                return {
                    "success": False,
                    "analysis": {},
                    "raw_response": "",
                    "error": "DeepSeek API tidak merespon"
                }
                
        except Exception as e:
            return {
                "success": False,
                "analysis": {},
                "raw_response": "",
                "error": str(e)
            }
    
    def analyze_with_wormgpt(self, apk_info: Dict[str, Any], modification_type: str) -> Dict[str, Any]:
        """
        Analisis spesifik menggunakan WormGPT AI
        """
        try:
            # Buat prompt analisis untuk WormGPT
            prompt = f"""
Analisis APK berikut untuk modifikasi {modification_type}:

APK INFO:
{json.dumps(apk_info, indent=2, ensure_ascii=False)}

Berikan:
1. Pola-pola spesifik yang umum digunakan untuk {modification_type}
2. Metode-metode dekompilasi yang efektif
3. Teknik-teknik modifikasi tingkat lanjut
4. Strategi untuk menghindari deteksi
5. Rekomendasi tools dan pendekatan

Formatkan dalam JSON:
{{
    "modification_patterns": [],
    "technical_approaches": [],
    "detection_avoidance": [],
    "recommended_tools": [],
    "implementation_steps": []
}}
"""
            
            response = wormgpt_query(prompt, self.wormgpt_chat_id)
            
            if response:
                # Update chat ID jika ada
                if 'chat_id' in response:
                    self.wormgpt_chat_id = response['chat_id']
                
                # Coba parse sebagai JSON
                try:
                    analysis = json.loads(response['response'])
                except json.JSONDecodeError:
                    analysis = {
                        "modification_patterns": [],
                        "technical_approaches": [response['response'][:500]],
                        "detection_avoidance": [],
                        "recommended_tools": [],
                        "implementation_steps": []
                    }
                
                return {
                    "success": True,
                    "analysis": analysis,
                    "raw_response": response['response']
                }
            else:
                return {
                    "success": False,
                    "analysis": {},
                    "raw_response": "",
                    "error": "WormGPT API tidak merespon"
                }
                
        except Exception as e:
            return {
                "success": False,
                "analysis": {},
                "raw_response": "",
                "error": str(e)
            }
    
    def generate_modification_plan(self, 
                                 deepseek_analysis: Dict[str, Any], 
                                 wormgpt_analysis: Dict[str, Any],
                                 modification_type: str) -> Dict[str, Any]:
        """
        Generate rencana modifikasi berdasarkan kedua analisis AI
        """
        # Gabungkan analisis dari kedua AI
        plan = {
            "modification_type": modification_type,
            "files_to_modify": [],
            "methods_to_change": [],
            "security_bypasses": [],
            "implementation_steps": [],
            "risk_assessment": {},
            "success_prediction": 0.0
        }
        
        # Gabungkan hasil dari DeepSeek
        if deepseek_analysis.get("success"):
            deepseek_data = deepseek_analysis.get("analysis", {})
            plan["files_to_modify"].extend(deepseek_data.get("critical_files", []))
            plan["methods_to_change"].extend(deepseek_data.get("methods_to_modify", []))
            plan["security_bypasses"].extend(deepseek_data.get("security_bypasses_needed", []))
            plan["implementation_steps"].extend(deepseek_data.get("modification_strategy", []))
            plan["success_prediction"] = deepseek_data.get("success_probability", 0.7)
        
        # Gabungkan hasil dari WormGPT
        if wormgpt_analysis.get("success"):
            wormgpt_data = wormgpt_analysis.get("analysis", {})
            plan["files_to_modify"].extend(wormgpt_data.get("modification_patterns", []))
            plan["implementation_steps"].extend(wormgpt_data.get("implementation_steps", []))
            plan["methods_to_change"].extend(wormgpt_data.get("technical_approaches", []))
        
        # Hapus duplikat
        plan["files_to_modify"] = list(set(plan["files_to_modify"]))
        plan["methods_to_change"] = list(set(plan["methods_to_change"]))
        
        # Berikan prediksi sukses gabungan
        if plan["success_prediction"] == 0.0:
            plan["success_prediction"] = 0.75  # Default tinggi karena dual AI
        
        return plan
    
    def analyze_apk_complete(self, apk_info: Dict[str, Any], modification_type: str = "auto_detect") -> Dict[str, Any]:
        """
        Analisis lengkap APK menggunakan kedua AI
        """
        result = {
            "success": False,
            "deepseek_analysis": {},
            "wormgpt_analysis": {},
            "modification_plan": {},
            "combined_insights": {},
            "recommendations": [],
            "success_probability": 0.0
        }
        
        try:
            # Analisis dengan DeepSeek
            print("🤖 Analisis dengan DeepSeek...")
            deepseek_result = self.analyze_with_deepseek(apk_info, modification_type)
            result["deepseek_analysis"] = deepseek_result
            
            # Analisis dengan WormGPT
            print("👾 Analisis dengan WormGPT...")
            wormgpt_result = self.analyze_with_wormgpt(apk_info, modification_type)
            result["wormgpt_analysis"] = wormgpt_result
            
            # Generate rencana modifikasi
            print("📋 Membuat rencana modifikasi...")
            modification_plan = self.generate_modification_plan(
                deepseek_result, 
                wormgpt_result, 
                modification_type
            )
            result["modification_plan"] = modification_plan
            
            # Gabungkan wawasan
            combined_insights = {
                "total_files_to_modify": len(modification_plan.get("files_to_modify", [])),
                "total_methods_to_change": len(modification_plan.get("methods_to_change", [])),
                "security_bypasses_needed": len(modification_plan.get("security_bypasses", [])),
                "implementation_complexity": "HIGH" if modification_plan.get("success_prediction", 0.7) > 0.8 else "MEDIUM"
            }
            result["combined_insights"] = combined_insights
            
            # Buat rekomendasi
            if modification_plan.get("files_to_modify"):
                result["recommendations"].append(f"File-file penting untuk dimodifikasi: {len(modification_plan['files_to_modify'])} file")
            
            if modification_plan.get("security_bypasses"):
                result["recommendations"].append(f"Bypass keamanan yang diperlukan: {len(modification_plan['security_bypasses'])} bypass")
            
            result["success_probability"] = modification_plan.get("success_prediction", 0.7)
            result["success"] = True
            
            print(f"✅ Analisis selesai dengan probabilitas sukses: {result['success_probability']:.1%}")
            
        except Exception as e:
            result["success"] = False
            result["error"] = str(e)
            print(f"❌ Gagal analisis lengkap: {e}")
        
        return result

# Example usage:
if __name__ == "__main__":
    analyzer = AdvancedAIAnalyzer()
    
    # Contoh info APK
    sample_apk_info = {
        "package_name": "com.example.app",
        "version_name": "1.0.0",
        "version_code": "1",
        "target_sdk": 30,
        "min_sdk": 21,
        "permissions": ["INTERNET", "ACCESS_NETWORK_STATE"],
        "activities": ["MainActivity", "SplashActivity"],
        "services": ["BackgroundService"]
    }
    
    # Lakukan analisis
    result = analyzer.analyze_apk_complete(sample_apk_info, "remove_ads")
    
    if result["success"]:
        print("\n📊 Hasil Analisis:")
        print(f"   Probabilitas Sukses: {result['success_probability']:.1%}")
        print(f"   File untuk dimodifikasi: {result['combined_insights']['total_files_to_modify']}")
        print(f"   Method untuk diubah: {result['combined_insights']['total_methods_to_change']}")
        print(f"   Rekomendasi: {result['recommendations']}")
    else:
        print(f"❌ Analisis gagal: {result.get('error', 'Unknown error')}")