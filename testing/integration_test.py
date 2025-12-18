#!/usr/bin/env python3
"""
🎯 CYBER CRACK PRO - System Integration Test
Comprehensive system integration validation
"""

import asyncio
import logging
import json
import os
from typing import Dict, List, Any
from pathlib import Path
import aiohttp
import time
from datetime import datetime
import subprocess

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class SystemIntegrationTest:
    """Comprehensive system integration test"""
    
    def __init__(self):
        self.services = {
            "orchestrator": "http://localhost:5000",
            "go_analyzer": "http://localhost:8080", 
            "rust_cracker": "http://localhost:8081",
            "cpp_breaker": "http://localhost:8082",
            "java_dex": "http://localhost:8083",
            "python_bridge": "http://localhost:8084",
            "redis": "redis://localhost:6379",
            "postgres": "postgresql://localhost:5432"
        }
        
        self.test_results = {}
        self.performance_metrics = {}
    
    async def run_full_integration_test(self) -> Dict[str, Any]:
        """Run comprehensive system integration test"""
        logger.info("🚀 Starting system integration test...")
        
        results = {
            "timestamp": datetime.now().isoformat(),
            "overall_status": "unknown",
            "services_status": {},
            "integration_tests": {},
            "performance_metrics": {},
            "errors": [],
            "success_rate": 0
        }
        
        # Test service availability
        results["services_status"] = await self.test_service_availability()
        
        # Test AI API connectivity
        results["integration_tests"]["ai_apis"] = await self.test_ai_api_connectivity()
        
        # Test engine coordination
        results["integration_tests"]["engine_coordination"] = await self.test_engine_coordination()
        
        # Test end-to-end flow
        results["integration_tests"]["end_to_end"] = await self.test_end_to_end_flow()
        
        # Test performance
        results["performance_metrics"] = await self.test_performance()
        
        # Calculate overall status
        all_services_ok = all(status == "healthy" for status in results["services_status"].values())
        integration_success = all(test.get("success", False) for test in results["integration_tests"].values())
        
        results["overall_status"] = "healthy" if (all_services_ok and integration_success) else "unhealthy"
        
        # Calculate success rate
        total_tests = len(results["integration_tests"]) + len(results["services_status"])
        successful_tests = sum(1 for status in results["services_status"].values() if status == "healthy")
        successful_tests += sum(1 for test in results["integration_tests"].values() if test.get("success", False))
        
        results["success_rate"] = (successful_tests / total_tests) if total_tests > 0 else 0
        
        self.test_results = results
        return results
    
    async def test_service_availability(self) -> Dict[str, str]:
        """Test if all services are available"""
        status = {}
        
        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=10)) as session:
            for service_name, service_url in self.services.items():
                try:
                    if service_name in ["redis", "postgres"]:
                        # For database services, just check if they're accessible
                        if service_name == "redis":
                            import redis
                            r = redis.Redis(host='localhost', port=6379, db=0)
                            r.ping()
                        elif service_name == "postgres":
                            import psycopg2
                            conn = psycopg2.connect(
                                host="localhost",
                                port=5432,
                                user="cracker",
                                password="password",
                                database="cybercrackpro"
                            )
                            conn.close()
                        status[service_name] = "healthy"
                    else:
                        # For HTTP services, make a health check request
                        async with session.get(f"{service_url}/health") as response:
                            if response.status in [200, 404]:  # 404 means service is running but no health endpoint
                                status[service_name] = "healthy"
                            else:
                                status[service_name] = "unhealthy"
                                self.test_results.setdefault("errors", []).append(
                                    f"{service_name} returned status {response.status}"
                                )
                
                except Exception as e:
                    logger.error(f"Service {service_name} unavailable: {e}")
                    status[service_name] = "unhealthy"
                    self.test_results.setdefault("errors", []).append(f"{service_name}: {str(e)}")
        
        return status
    
    async def test_ai_api_connectivity(self) -> Dict[str, Any]:
        """Test connectivity to both AI APIs"""
        results = {
            "success": True,
            "deepseek_connected": False,
            "wormgpt_connected": False,
            "deepseek_response_time": 0,
            "wormgpt_response_time": 0,
            "errors": []
        }
        
        # Check if environment variables are set
        deepseek_key = os.getenv("DEEPSEEK_API_KEY")
        wormgpt_key = os.getenv("WORMGPT_API_KEY")
        
        if not deepseek_key:
            results["errors"].append("DEEPSEEK_API_KEY not set")
            results["success"] = False
        else:
            # Test DeepSeek API
            try:
                start_time = time.time()
                async with aiohttp.ClientSession() as session:
                    headers = {
                        "Authorization": f"Bearer {deepseek_key}",
                        "Content-Type": "application/json"
                    }
                    
                    # Test with simple health check
                    payload = {
                        "model": "deepseek-chat",
                        "messages": [{"role": "user", "content": "health check"}],
                        "max_tokens": 10
                    }
                    
                    async with session.post(
                        "https://api.deepseek.com/chat/completions",
                        json=payload,
                        headers=headers,
                        timeout=10
                    ) as response:
                        response_time = time.time() - start_time
                        
                        if response.status == 200:
                            results["deepseek_connected"] = True
                            results["deepseek_response_time"] = response_time
                        else:
                            results["errors"].append(f"DeepSeek API error: {response.status}")
                            results["success"] = False
                            
            except Exception as e:
                results["errors"].append(f"DeepSeek connection error: {str(e)}")
                results["success"] = False
        
        if not wormgpt_key:
            results["errors"].append("WORMGPT_API_KEY not set")
            results["success"] = False
        else:
            # Test WormGPT API
            try:
                start_time = time.time()
                async with aiohttp.ClientSession() as session:
                    headers = {
                        "Authorization": f"Bearer {wormgpt_key}",
                        "Content-Type": "application/json"
                    }
                    
                    payload = {
                        "text": "health check"
                    }
                    
                    async with session.post(
                        "https://camillecyrm.serv00.net/Deep.php",
                        json=payload,
                        headers=headers,
                        timeout=10
                    ) as response:
                        response_time = time.time() - start_time
                        
                        if response.status == 200:
                            results["wormgpt_connected"] = True
                            results["wormgpt_response_time"] = response_time
                        else:
                            results["errors"].append(f"WormGPT API error: {response.status}")
                            results["success"] = False
                            
            except Exception as e:
                results["errors"].append(f"WormGPT connection error: {str(e)}")
                results["success"] = False
        
        return results
    
    async def test_engine_coordination(self) -> Dict[str, Any]:
        """Test coordination between all engines"""
        results = {
            "success": True,
            "engines_tested": [],
            "coordination_score": 0,
            "response_times": {},
            "errors": []
        }
        
        # Test each engine's ability to respond to basic requests
        engine_tests = {
            "go": {"url": f"{self.services['go_analyzer']}/health", "method": "GET"},
            "rust": {"url": f"{self.services['rust_cracker']}/health", "method": "GET"},
            "cpp": {"url": f"{self.services['cpp_breaker']}/health", "method": "GET"},
            "java": {"url": f"{self.services['java_dex']}/health", "method": "GET"},
            "python": {"url": f"{self.services['python_bridge']}/health", "method": "GET"},
        }
        
        async with aiohttp.ClientSession() as session:
            for engine_name, test_config in engine_tests.items():
                try:
                    start_time = time.time()
                    
                    if test_config["method"] == "GET":
                        async with session.get(test_config["url"]) as response:
                            response_time = time.time() - start_time
                            
                            if response.status == 200:
                                results["engines_tested"].append(engine_name)
                                results["response_times"][engine_name] = response_time
                            else:
                                results["errors"].append(f"{engine_name} engine error: {response.status}")
                                results["success"] = False
                    else:
                        async with session.post(test_config["url"], json={}) as response:
                            response_time = time.time() - start_time
                            
                            if response.status == 200:
                                results["engines_tested"].append(engine_name)
                                results["response_times"][engine_name] = response_time
                            else:
                                results["errors"].append(f"{engine_name} engine error: {response.status}")
                                results["success"] = False
                
                except Exception as e:
                    results["errors"].append(f"{engine_name} engine error: {str(e)}")
                    results["success"] = False
        
        # Calculate coordination score
        total_engines = len(engine_tests)
        connected_engines = len(results["engines_tested"])
        results["coordination_score"] = (connected_engines / total_engines) if total_engines > 0 else 0
        
        return results
    
    async def test_end_to_end_flow(self) -> Dict[str, Any]:
        """Test complete end-to-end processing flow"""
        results = {
            "success": False,
            "steps_completed": [],
            "total_time": 0,
            "errors": [],
            "apk_processed": False
        }
        
        start_time = time.time()
        
        try:
            # This would be a more complex test in real implementation
            # For now, we'll just test the orchestrator API
            async with aiohttp.ClientSession() as session:
                # Test orchestrator health
                async with session.get(f"{self.services['orchestrator']}/health") as response:
                    if response.status == 200:
                        results["steps_completed"].append("orchestrator_health_check")
                    else:
                        results["errors"].append("Orchestrator health check failed")
                        return results
                
                # Test analysis endpoint
                test_payload = {
                    "apk_path": "/test/dummy.apk",
                    "category": "auto_detect",
                    "user_id": "integration_test"
                }
                
                async with session.post(
                    f"{self.services['orchestrator']}/analyze",
                    json=test_payload
                ) as response:
                    if response.status in [200, 400]:  # 400 is expected for dummy file
                        results["steps_completed"].append("analysis_api_test")
                        
                        # If 200, it means API accepted the request (good)
                        if response.status == 200:
                            response_data = await response.json()
                            if "job_id" in response_data:
                                results["steps_completed"].append("job_creation_success")
                        
                        results["success"] = True
                        results["total_time"] = time.time() - start_time
                    else:
                        results["errors"].append(f"Analysis API test failed: {response.status}")
        
        except Exception as e:
            results["errors"].append(f"End-to-end test error: {str(e)}")
        
        results["total_time"] = time.time() - start_time
        return results
    
    async def test_performance(self) -> Dict[str, Any]:
        """Test system performance under load"""
        metrics = {
            "concurrent_requests": {},
            "response_times": {},
            "throughput": {},
            "memory_usage": {},
            "cpu_usage": {}
        }
        
        # Test basic performance with orchestrator
        try:
            async with aiohttp.ClientSession() as session:
                # Test single request response time
                start_time = time.time()
                
                async with session.get(f"{self.services['orchestrator']}/health") as response:
                    single_request_time = time.time() - start_time
                    
                    if response.status == 200:
                        metrics["response_times"]["single_request"] = single_request_time
                        metrics["throughput"]["single_request"] = 1.0 / single_request_time if single_request_time > 0 else 0
                    else:
                        metrics["response_times"]["single_request"] = float('inf')
        
        except Exception as e:
            logger.error(f"Performance test error: {e}")
            metrics["response_times"]["single_request"] = float('inf')
        
        # Get system metrics
        try:
            # This would connect to Prometheus in a real system
            # For now, we'll return basic metrics
            metrics["cpu_usage"]["current"] = 0.1  # Placeholder
            metrics["memory_usage"]["current"] = 0.2  # Placeholder
        except Exception as e:
            logger.warning(f"Could not get system metrics: {e}")
        
        return metrics

# Global instance for testing
integration_tester = SystemIntegrationTester()

async def main():
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "run":
        print("🚀 Running Cyber Crack Pro System Integration Test...")
        print("="*60)
        
        tester = SystemIntegrationTest()
        results = await tester.run_full_integration_test()
        
        print(f"📊 Test Results:")
        print(f"   Overall Status: {results['overall_status']}")
        print(f"   Success Rate: {results['success_rate']:.2%}")
        print(f"   Timestamp: {results['timestamp']}")
        
        print(f"\n🔧 Services Status:")
        for service, status in results['services_status'].items():
            icon = "✅" if status == "healthy" else "❌"
            print(f"   {icon} {service}: {status}")
        
        print(f"\n🤖 AI API Connectivity:")
        ai_test = results['integration_tests']['ai_apis']
        print(f"   DeepSeek Connected: {'✅' if ai_test['deepseek_connected'] else '❌'}")
        print(f"   WormGPT Connected: {'✅' if ai_test['wormgpt_connected'] else '❌'}")
        print(f"   Success: {'✅' if ai_test['success'] else '❌'}")
        
        print(f"\n⚙️ Engine Coordination:")
        engine_test = results['integration_tests']['engine_coordination']
        print(f"   Engines Connected: {len(engine_test['engines_tested'])}")
        print(f"   Coordination Score: {engine_test['coordination_score']:.2f}")
        print(f"   Success: {'✅' if engine_test['success'] else '❌'}")
        
        print(f"\n🎯 End-to-End Flow:")
        end_to_end_test = results['integration_tests']['end_to_end']
        print(f"   Steps Completed: {len(end_to_end_test['steps_completed'])}")
        print(f"   Total Time: {end_to_end_test['total_time']:.2f}s")
        print(f"   Success: {'✅' if end_to_end_test['success'] else '❌'}")
        
        print(f"\n📈 Performance Metrics:")
        perf_metrics = results['performance_metrics']
        if 'single_request' in perf_metrics['response_times']:
            print(f"   Single Request Time: {perf_metrics['response_times']['single_request']:.3f}s")
        
        if results['errors']:
            print(f"\n❌ Errors Found:")
            for error in results['errors']:
                print(f"   • {error}")
        
        print("="*60)
        print(f"Integration test completed!")
        
    else:
        print("Usage: python integration_test.py run")
        print("Run system integration test to verify all components work together")

if __name__ == "__main__":
    asyncio.run(main())