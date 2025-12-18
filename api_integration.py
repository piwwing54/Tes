import requests
import re
import json
import time
import asyncio
import aiohttp
from typing import Optional, Dict, Any


class DeepSeekAPI:
    """
    Integrasi dengan API DeepSeek menggunakan metode yang Anda berikan
    """
    
    def __init__(self):
        self.base_url = "https://chat-deep.ai"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0',
            'Origin': self.base_url,
            'Referer': self.base_url,
            'Content-Type': 'application/x-www-form-urlencoded'
        })

    def get_nonce(self) -> Optional[str]:
        """Mendapatkan nonce dari halaman utama"""
        try:
            response = self.session.get(f'{self.base_url}/', timeout=10)
            if response.status_code != 200:
                return None
            
            patterns = [
                r'"nonce":"([a-f0-9]+)"',
                r"nonce[\"']?\s*:\s*[\"']([a-f0-9]+)[\"']"
            ]
            
            for pattern in patterns:
                match = re.search(pattern, response.text)
                if match:
                    return match.group(1)
                    
            return None
        except Exception:
            return None

    def send_message(self, message: str) -> Optional[Dict[str, Any]]:
        """Mengirim pesan dan mendapatkan respons dari API"""
        nonce = self.get_nonce()
        if not nonce:
            return None
            
        url = f"{self.base_url}/wp-admin/admin-ajax.php"
        payload = {
            'action': 'deepseek_chat',
            'message': message,
            'model': 'deepseek-chat',
            'nonce': nonce,
            'save_conversation': '0',
            'session_only': '1'
        }
        
        try:
            response = self.session.post(url, data=payload, timeout=30)
            if response.status_code == 200:
                json_data = response.json()
                if json_data.get('success'):
                    data = json_data.get('data', {})
                    return {
                        'response': data.get('response', ''),
                        'success': True
                    }
            return None
        except Exception as e:
            print(f"Error in DeepSeek API: {str(e)}")
            return None


class WormGPTAPI:
    """
    Integrasi dengan API WormGPT menggunakan metode yang Anda berikan
    """
    
    def __init__(self):
        self.base_url = "https://camillecyrm.serv00.net/Deep.php"
        self.chat_id = None
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json'
        })

    def create_conversation(self, message: str) -> Optional[Dict[str, Any]]:
        """
        Membuat percakapan baru
        """
        try:
            response = self.session.post(
                self.base_url,
                json={'text': message},
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 'success':
                    self.chat_id = data.get('chat_id')
                    return {
                        'chat_id': self.chat_id,
                        'response': data.get('reply', ''),
                        'success': True
                    }
            return None
        except Exception as e:
            print(f"Error in WormGPT create_conversation: {str(e)}")
            return None

    def continue_conversation(self, message: str) -> Optional[Dict[str, Any]]:
        """
        Melanjutkan percakapan yang sudah ada
        """
        if not self.chat_id:
            return self.create_conversation(message)
        
        try:
            payload = {
                'chat': self.chat_id,
                'text': message
            }
            
            response = self.session.post(
                self.base_url,
                params=payload,  # Menggunakan GET parameter untuk percakapan yang berkelanjutan
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 'success':
                    return {
                        'chat_id': self.chat_id,
                        'response': data.get('reply', ''),
                        'success': True
                    }
            return None
        except Exception as e:
            print(f"Error in WormGPT continue_conversation: {str(e)}")
            return None

    def send_message(self, message: str) -> Optional[Dict[str, Any]]:
        """
        Mengirim pesan dan menangani pembuatan percakapan otomatis
        """
        if self.chat_id is None:
            result = self.create_conversation(message)
        else:
            result = self.continue_conversation(message)
        
        return result


class AIAPIManager:
    """
    Pengelola untuk mengintegrasikan kedua API AI
    """
    
    def __init__(self):
        self.deepseek = DeepSeekAPI()
        self.wormgpt = WormGPTAPI()
    
    def query_deepseek(self, prompt: str) -> str:
        """Query ke DeepSeek API"""
        result = self.deepseek.send_message(prompt)
        return result['response'] if result and result['success'] else "Error: Failed to get response from DeepSeek"
    
    def query_wormgpt(self, prompt: str) -> str:
        """Query ke WormGPT API"""
        result = self.wormgpt.send_message(prompt)
        return result['response'] if result and result['success'] else "Error: Failed to get response from WormGPT"
    
    def query_both_apis(self, prompt: str) -> Dict[str, str]:
        """Query ke kedua API dan kembalikan hasilnya"""
        results = {}
        results['deepseek'] = self.query_deepseek(prompt)
        results['wormgpt'] = self.query_wormgpt(prompt)
        return results


# Fungsi untuk pengujian
async def test_apis():
    """Fungsi untuk menguji API"""
    manager = AIAPIManager()
    
    test_prompt = "Hello, this is a test."
    print("Testing APIs...")
    
    # Test DeepSeek
    print("\nTesting DeepSeek API:")
    ds_response = manager.query_deepseek(test_prompt)
    print(f"Response: {ds_response[:100]}...")
    
    # Test WormGPT
    print("\nTesting WormGPT API:")
    wg_response = manager.query_wormgpt(test_prompt)
    print(f"Response: {wg_response[:100]}...")
    
    # Test both
    print("\nTesting both APIs:")
    both = manager.query_both_apis(test_prompt)
    print(f"DeepSeek: {both['deepseek'][:100]}...")
    print(f"WormGPT: {both['wormgpt'][:100]}...")


if __name__ == "__main__":
    # Menjalankan pengujian
    asyncio.run(test_apis())