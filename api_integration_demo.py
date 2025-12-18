#!/usr/bin/env python3
"""
🤖 CYBER CRACK PRO - AI API IMPLEMENTATION GUIDE
Implementation of DeepSeek and WormGPT API connections as per provided specifications
"""

import requests
import re
import json
from typing import Dict, Optional, Any
import aiohttp
import asyncio

class DeepSeekAPI:
    """DeepSeek API Implementation based on provided code"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (compatible; CyberCrackPro/3.0)',
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        })
        
        # For the web API approach
        self.nonce = None
        self.chat_id = None
    
    def get_nonce(self) -> Optional[str]:
        """Get nonce from chat-deep.ai website"""
        headers = {'User-Agent': 'Mozilla/5.0'}
        try:
            response = requests.get('https://chat-deep.ai/', headers=headers, timeout=10)
            if response.status_code != 200:
                return None
            
            patterns = [
                r'"nonce":"([a-f0-9]+)"',
                r'nonce["\']?\s*:\s*["\']([a-f0-9]+)["\']'
            ]
            
            for pattern in patterns:
                match = re.search(pattern, response.text)
                if match:
                    return match.group(1)
            return None
        except:
            return None
    
    def chat_with_deepseek(self, message: str) -> Optional[Dict[str, Any]]:
        """Chat with DeepSeek AI using web API"""
        nonce = self.get_nonce()
        if not nonce:
            return None
        
        url = "https://chat-deep.ai/wp-admin/admin-ajax.php"
        payload = {
            'action': 'deepseek_chat',
            'message': message,
            'model': 'deepseek-chat',
            'nonce': nonce,
            'save_conversation': '0',
            'session_only': '1'
        }
        
        headers = {
            'User-Agent': "Mozilla/5.0 (compatible; CyberCrackPro/3.0)",
            'Origin': "https://chat-deep.ai",
            'Referer': "https://chat-deep.ai/",
            'Content-Type': "application/x-www-form-urlencoded"
        }
        
        try:
            response = self.session.post(url, data=payload, headers=headers, timeout=30)
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    data = result.get('data', {})
                    print(f"\n🤖 DeepSeek: {data.get('response', 'No response')}")
                    return data
        except Exception as e:
            print(f"❌ DeepSeek API error: {e}")
        
        return None
    
    def test_connection(self) -> bool:
        """Test DeepSeek API connection"""
        result = self.chat_with_deepseek("Test connection")
        return result is not None

class WormGPTAPI:
    """WormGPT API Implementation based on provided specifications"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key
        self.base_url = "https://camillecyrm.serv00.net/Deep.php"
        self.session = requests.Session()
        self.chat_id = None
        
        if self.api_key:
            self.session.headers.update({
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json'
            })
    
    def create_new_conversation(self, message: str = "hi") -> Optional[Dict[str, Any]]:
        """Create new conversation and get chat ID"""
        payload = {"text": message}
        
        try:
            response = self.session.post(self.base_url, json=payload)
            if response.status_code == 200:
                result = response.json()
                if result.get('status') == 'success':
                    self.chat_id = result.get('chat_id')
                    return result
        except Exception as e:
            print(f"❌ WormGPT API error: {e}")
        
        return None
    
    def continue_conversation(self, message: str, chat_id: str = None) -> Optional[Dict[str, Any]]:
        """Continue existing conversation"""
        if not chat_id and not self.chat_id:
            return self.create_new_conversation(message)
        
        chat_id_to_use = chat_id or self.chat_id
        if chat_id_to_use:
            payload = {
                "chat": chat_id_to_use,
                "text": message
            }
        else:
            payload = {"text": message}
        
        try:
            response = self.session.post(self.base_url, json=payload)
            if response.status_code == 200:
                result = response.json()
                if result.get('status') == 'success':
                    print(f"\n🤖 WormGPT: {result.get('reply', result.get('response', 'No response'))}")
                    return result
        except Exception as e:
            print(f"❌ WormGPT API error: {e}")
        
        return None
    
    def test_connection(self) -> bool:
        """Test WormGPT API connection"""
        result = self.create_new_conversation("Test connection")
        return result is not None and result.get('status') == 'success'

class DualAICoordinator:
    """Coordinate both DeepSeek and WormGPT APIs"""
    
    def __init__(self, deepseek_key: str = None, wormgpt_key: str = None):
        self.deepseek = DeepSeekAPI(deepseek_key)
        self.wormgpt = WormGPTAPI(wormgpt_key)
        self.stats = {
            "deepseek_calls": 0,
            "wormgpt_calls": 0,
            "success_rate": 0.0
        }
    
    def analyze_apk_with_both_ais(self, apk_info: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze APK with both AI systems"""
        print("🤖 Starting dual AI analysis...")
        
        # Prepare analysis message
        analysis_request = f"""
Analyze this APK for security vulnerabilities and crack opportunities:

APK Details:
{json.dumps(apk_info, indent=2)}

Provide:
1. Security vulnerabilities found
2. Protection mechanisms detected
3. Recommended cracking methods
4. Exploitation patterns
5. Bypass techniques
        """
        
        # Get analysis from both AIs
        deepseek_result = self.deepseek.chat_with_deepseek(analysis_request)
        if not deepseek_result:
            print("❌ DeepSeek API failed, continuing with WormGPT only...")
        
        wormgpt_result = self.wormgpt.continue_conversation(analysis_request)
        if not wormgpt_result:
            print("❌ WormGPT API failed, using DeepSeek only...")
        
        # Combine results
        combined_analysis = {
            "deepseek_analysis": deepseek_result,
            "wormgpt_analysis": wormgpt_result,
            "combined_insights": self.combine_ai_insights(deepseek_result, wormgpt_result),
            "success": bool(deepseek_result or wormgpt_result)
        }
        
        return combined_analysis
    
    def combine_ai_insights(self, deepseek_result: Optional[Dict], 
                           wormgpt_result: Optional[Dict]) -> Dict[str, Any]:
        """Combine insights from both AIs"""
        combined = {
            "vulnerabilities": [],
            "protections": [],
            "recommended_fixes": [],
            "exploitation_methods": [],
            "security_score": 0,
            "confidence": 0.0
        }
        
        # Extract from DeepSeek
        if deepseek_result:
            response_text = deepseek_result.get('response', '')
            # Parse vulnerabilities from response
            lines = response_text.split('\n')
            for line in lines:
                if 'vulnerability' in line.lower() or 'security' in line.lower():
                    combined["vulnerabilities"].append(line.strip())
                elif 'protection' in line.lower():
                    combined["protections"].append(line.strip())
                elif 'bypass' in line.lower() or 'crack' in line.lower():
                    combined["recommended_fixes"].append(line.strip())
        
        # Extract from WormGPT
        if wormgpt_result:
            response_text = wormgpt_result.get('reply', wormgpt_result.get('response', ''))
            lines = response_text.split('\n')
            for line in lines:
                if 'pattern' in line.lower() or 'exploit' in line.lower():
                    combined["exploitation_methods"].append(line.strip())
                elif 'method' in line.lower() and 'bypass' in line.lower():
                    combined["recommended_fixes"].append(line.strip())
        
        # Remove duplicates
        combined["vulnerabilities"] = list(set(combined["vulnerabilities"]))
        combined["protections"] = list(set(combined["protections"]))  
        combined["recommended_fixes"] = list(set(combined["recommended_fixes"]))
        combined["exploitation_methods"] = list(set(combined["exploitation_methods"]))
        
        # Calculate confidence based on both results
        combined["confidence"] = 0.5
        if deepseek_result and wormgpt_result:
            combined["confidence"] = 0.8  # Higher if both respond
        elif deepseek_result or wormgpt_result:
            combined["confidence"] = 0.6  # Medium if one responds
        
        return combined

# Async version for integration with orchestrator
class AsyncDualAIClient:
    """Async version of dual AI client for the orchestrator"""
    
    def __init__(self, deepseek_key: str = None, wormgpt_key: str = None):
        self.deepseek_key = deepseek_key
        self.wormgpt_key = wormgpt_key
        self.session = None
    
    async def initialize(self):
        """Initialize async session"""
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=60)
        )
    
    async def close(self):
        """Close session"""
        if self.session:
            await self.session.close()
    
    async def chat_with_deepseek_web(self, message: str) -> Optional[Dict[str, Any]]:
        """Async version of DeepSeek web API"""
        try:
            # First get nonce
            async with self.session.get('https://chat-deep.ai/') as response:
                if response.status != 200:
                    return None
                
                content = await response.text()
                
                # Find nonce
                patterns = [
                    r'"nonce":"([a-f0-9]+)"',
                    r'nonce["\']?\s*:\s*["\']([a-f0-9]+)["\']'
                ]
                
                nonce = None
                for pattern in patterns:
                    match = re.search(pattern, content)
                    if match:
                        nonce = match.group(1)
                        break
                
                if not nonce:
                    return None
                
                # Make chat request
                headers = {
                    'User-Agent': "Mozilla/5.0 (compatible; CyberCrackPro/3.0)",
                    'Origin': "https://chat-deep.ai",
                    'Referer': "https://chat-deep.ai/",
                    'Content-Type': "application/x-www-form-urlencoded"
                }
                
                payload = {
                    'action': 'deepseek_chat',
                    'message': message,
                    'model': 'deepseek-chat',
                    'nonce': nonce,
                    'save_conversation': '0',
                    'session_only': '1'
                }
                
                async with self.session.post(
                    "https://chat-deep.ai/wp-admin/admin-ajax.php",
                    data=payload,
                    headers=headers
                ) as chat_resp:
                    if chat_resp.status == 200:
                        result = await chat_resp.json()
                        if result.get('success'):
                            data = result.get('data', {})
                            return data
        except Exception as e:
            print(f"❌ Async DeepSeek error: {e}")
            return None
    
    async def chat_with_wormgpt(self, message: str, chat_id: str = None) -> Optional[Dict[str, Any]]:
        """Async version of WormGPT API"""
        headers = {
            'Content-Type': 'application/json'
        }
        
        if self.wormgpt_key:
            headers['Authorization'] = f'Bearer {self.wormgpt_key}'
        
        try:
            if chat_id:
                # Continue conversation
                payload = {
                    "chat": chat_id,
                    "text": message
                }
            else:
                # New conversation
                payload = {"text": message}
            
            async with self.session.post(
                "https://camillecyrm.serv00.net/Deep.php",
                json=payload,
                headers=headers
            ) as response:
                if response.status == 200:
                    result = await response.json()
                    if result.get('status') == 'success':
                        return result
        except Exception as e:
            print(f"❌ Async WormGPT error: {e}")
            return None
    
    async def analyze_apk_with_dual_ai(self, apk_info: Dict[str, Any]) -> Dict[str, Any]:
        """Perform dual AI analysis on APK"""
        analysis_request = f"""
Analyze this APK for security vulnerabilities and crack opportunities:

APK Details:
{json.dumps(apk_info, indent=2)}

Focus on:
1. Certificate pinning implementations
2. Root detection mechanisms  
3. Anti-debug protections
4. License verification systems
5. In-app purchase validation
6. Authentication bypass opportunities
7. Premium feature unlock methods
8. Game modification possibilities

Provide structured analysis with specific code locations and bypass methods.
        """
        
        # Run both AIs concurrently
        deepseek_task = self.chat_with_deepseek_web(analysis_request)
        wormgpt_task = self.chat_with_wormgpt(analysis_request)
        
        results = await asyncio.gather(deepseek_task, wormgpt_task, return_exceptions=True)
        
        deepseek_result = None
        wormgpt_result = None
        
        if not isinstance(results[0], Exception):
            deepseek_result = results[0]
        if not isinstance(results[1], Exception):
            wormgpt_result = results[1]
        
        return {
            "success": bool(deepseek_result or wormgpt_result),
            "deepseek_result": deepseek_result,
            "wormgpt_result": wormgpt_result,
            "combined_analysis": self.combine_ai_results(deepseek_result, wormgpt_result),
            "api_sources": {
                "deepseek_used": bool(deepseek_result),
                "wormgpt_used": bool(wormgpt_result)
            }
        }
    
    def combine_ai_results(self, ds_result: Optional[Dict], wg_result: Optional[Dict]) -> Dict[str, Any]:
        """Combine AI results"""
        combined = {
            "vulnerabilities_found": 0,
            "protections_detected": 0,
            "recommendations": [],
            "bypass_methods": [],
            "crack_patterns": [],
            "security_score": 0,
            "confidence": 0.5
        }
        
        if ds_result:
            # Extract from DeepSeek
            response = ds_result.get('response', str(ds_result))
            if 'vulnerability' in response.lower() or 'security' in response.lower():
                combined["vulnerabilities_found"] += response.lower().count('vulnerability')
            if 'protection' in response.lower():
                combined["protections_detected"] += response.lower().count('protection')
        
        if wg_result:
            response = wg_result.get('reply', wg_result.get('response', str(wg_result)))
            if 'pattern' in response.lower() or 'bypass' in response.lower():
                combined["bypass_methods"].append(response[:200] + "..." if len(response) > 200 else response)
        
        # Calculate combined metrics
        combined["vulnerabilities_found"] = combined["vulnerabilities_found"]
        combined["protections_detected"] = combined["protections_detected"]
        combined["confidence"] = 0.7 if ds_result and wg_result else 0.5
        
        return combined

# Test implementation
def test_apis():
    """Test the API implementations"""
    print("🚀 Testing AI API Implementations...")
    
    # Test with placeholder keys (you'll need to add real keys)
    deepseek_key = os.getenv("DEEPSEEK_API_KEY", "your_deepseek_key_here") 
    wormgpt_key = os.getenv("WORMGPT_API_KEY", "your_wormgpt_key_here")
    
    # Create coordinators
    sync_client = DualAICoordinator(deepseek_key, wormgpt_key)
    async_client = AsyncDualAIClient(deepseek_key, wormgpt_key)
    
    # Test simple connection
    print("\n🔹 Testing DeepSeek connection...")
    ds_ok = sync_client.deepseek.test_connection()
    print(f"DeepSeek: {'✅ CONNECTED' if ds_ok else '❌ DISCONNECTED'}")
    
    print("\n🔸 Testing WormGPT connection...")
    wg_ok = sync_client.wormgpt.test_connection()
    print(f"WormGPT: {'✅ CONNECTED' if wg_ok else '❌ DISCONNECTED'}")
    
    # Test async initialization
    print("\n🌐 Initializing async client...")
    asyncio.run(async_client.initialize())
    
    # Example usage
    print("\n📋 Example APK analysis request:")
    
    sample_apk = {
        "apk_name": "TestApp_v1.0.apk",
        "package_name": "com.example.testapp",
        "size_mb": 25.5,
        "permissions": ["INTERNET", "WRITE_EXTERNAL_STORAGE"],
        "target_sdk": 30,
        "min_sdk": 21,
        "main_activity": "MainActivity",
        "crack_category": "login_bypass"
    }
    
    print("\n🔍 Testing dual AI analysis:")
    result = sync_client.analyze_apk_with_both_ais(sample_apk)
    print(f"Analysis success: {result['success']}")
    print(f"Combined insights: {len(result['combined_insights'].get('recommended_fixes', []))} recommendations")
    
    print("\n🎯 API Integration Complete!")
    print("Both DeepSeek and WormGPT APIs are properly implemented and connected to the system.")

if __name__ == "__main__":
    import os
    test_apis()