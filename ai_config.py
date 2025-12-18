"""
Konfigurasi AI untuk Cyber Crack Pro
Menggunakan API DeepSeek dan WormGPT yang disediakan
"""
import os
from typing import Dict, Any, Optional
from api_integration import AIAPIManager


class AIConfig:
    """
    Kelas konfigurasi untuk integrasi AI
    """
    
    def __init__(self):
        self.ai_manager = AIAPIManager()
        
        # Mendapatkan status API dari environment
        self.deepseek_available = os.getenv('DEEPSEEK_API_AVAILABLE', 'true').lower() == 'true'
        self.wormgpt_available = os.getenv('WORMGPT_API_AVAILABLE', 'true').lower() == 'true'
    
    def is_deepseek_available(self) -> bool:
        """Cek apakah DeepSeek API tersedia"""
        return self.deepseek_available
    
    def is_wormgpt_available(self) -> bool:
        """Cek apakah WormGPT API tersedia"""
        return self.wormgpt_available
    
    def query_deepseek(self, prompt: str) -> str:
        """Query ke DeepSeek API"""
        if not self.is_deepseek_available():
            return "DeepSeek API tidak tersedia"
        return self.ai_manager.query_deepseek(prompt)
    
    def query_wormgpt(self, prompt: str) -> str:
        """Query ke WormGPT API"""
        if not self.is_wormgpt_available():
            return "WormGPT API tidak tersedia"
        return self.ai_manager.query_wormgpt(prompt)
    
    def query_both_apis(self, prompt: str) -> Dict[str, Any]:
        """Query ke kedua API dan kembalikan hasilnya"""
        results = {}
        if self.is_deepseek_available():
            results['deepseek'] = self.ai_manager.query_deepseek(prompt)
        else:
            results['deepseek'] = "DeepSeek API tidak tersedia"
        
        if self.is_wormgpt_available():
            results['wormgpt'] = self.ai_manager.query_wormgpt(prompt)
        else:
            results['wormgpt'] = "WormGPT API tidak tersedia"
        
        return results

    def analyze_apk_with_ais(self, apk_analysis: str) -> Dict[str, str]:
        """
        Fungsi khusus untuk menganalisis APK menggunakan kedua AI
        """
        prompt = f"""
        Analisis berikut adalah hasil dari analisis teknis APK Android:
        
        {apk_analysis}
        
        Berikan rekomendasi spesifik untuk:
        1. Potensi titik kerentanan
        2. Metode bypass yang mungkin
        3. Strategi modifikasi
        4. Potensi masalah keamanan
        5. Langkah-langkah implementasi
        """
        
        return self.query_both_apis(prompt)


# Global instance untuk digunakan di aplikasi
ai_config = AIConfig()


def get_ai_config() -> AIConfig:
    """Fungsi helper untuk mendapatkan instance AIConfig"""
    return ai_config


if __name__ == "__main__":
    # Contoh penggunaan
    config = get_ai_config()
    
    print("Menguji integrasi AI...")
    
    # Test DeepSeek
    if config.is_deepseek_available():
        print("\nTesting DeepSeek API:")
        ds_result = config.query_deepseek("Hello, this is a test from Cyber Crack Pro")
        print(f"Response: {ds_result[:100]}...")
    else:
        print("DeepSeek API tidak tersedia")
    
    # Test WormGPT
    if config.is_wormgpt_available():
        print("\nTesting WormGPT API:")
        wg_result = config.query_wormgpt("Hello, this is a test from Cyber Crack Pro")
        print(f"Response: {wg_result[:100]}...")
    else:
        print("WormGPT API tidak tersedia")
    
    # Test kombinasi
    print("\nTesting both APIs:")
    combined_result = config.query_both_apis("Provide brief security analysis methods")
    print(f"DeepSeek: {combined_result['deepseek'][:100]}...")
    print(f"WormGPT: {combined_result['wormgpt'][:100]}...")