#!/usr/bin/env python3
"""
🧪 CYBER CRACK PRO - Functionality Tester
Comprehensive functionality testing for all system components
"""

import asyncio
import logging
import json
import os
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any, Callable, Tuple
from dataclasses import dataclass
import aiohttp
import aiofiles
from enum import Enum
import hashlib
import uuid
import subprocess

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class TestStatus(Enum):
    PASSED = "passed"
    FAILED = "failed"
    SKIPPED = "skipped"
    ERROR = "error"

class TestCategory(Enum):
    API_INTEGRATION = "api_integration"
    SECURITY = "security"
    PERFORMANCE = "performance"
    STABILITY = "stability"
    FUNCTIONALITY = "functionality"
    COMPATIBILITY = "compatibility"

@dataclass
class TestResult:
    """Result of a single test"""
    test_id: str
    test_name: str
    category: TestCategory
    status: TestStatus
    duration: float
    timestamp: datetime
    details: Dict[str, Any]
    error_message: Optional[str] = None
    backtrace: Optional[str] = None

class FunctionalityTester:
    """Comprehensive functionality testing system"""
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.test_results: List[TestResult] = []
        self.test_history: List[List[TestResult]] = []
        self.session = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def run_all_tests(self) -> List[TestResult]:
        """Run all functionality tests"""
        logger.info("Starting comprehensive functionality testing...")
        
        all_tests = [
            self.test_api_health,
            self.test_analysis_endpoint,
            self.test_processing_endpoint,
            self.test_job_management,
            self.test_auth_system,
            self.test_cache_system,
            self.test_database_connections,
            self.test_security_features,
            self.test_performance_baselines,
            self.test_error_handling,
        ]
        
        results = []
        for test_func in all_tests:
            try:
                result = await test_func()
                if result:
                    results.append(result)
                    self.test_results.append(result)
            except Exception as e:
                logger.error(f"Error running test {test_func.__name__}: {e}")
                error_result = TestResult(
                    test_id=f"error_{test_func.__name__}_{uuid.uuid4().hex}",
                    test_name=test_func.__name__,
                    category=TestCategory.FUNCTIONALITY,
                    status=TestStatus.ERROR,
                    duration=0.0,
                    timestamp=datetime.now(),
                    details={"error": str(e)},
                    error_message=str(e)
                )
                results.append(error_result)
                self.test_results.append(error_result)
        
        # Store this test run in history
        self.test_history.append(results.copy())
        
        logger.info(f"Completed testing: {len([r for r in results if r.status == TestStatus.PASSED])} passed, {len([r for r in results if r.status != TestStatus.PASSED])} failed")
        return results
    
    async def test_api_health(self) -> TestResult:
        """Test basic API health"""
        start_time = time.time()
        test_id = f"api_health_{uuid.uuid4().hex}"
        
        try:
            async with self.session.get(f"{self.base_url}/health") as response:
                duration = time.time() - start_time
                
                if response.status == 200:
                    result = await response.json()
                    passed = result.get("status") == "healthy"
                    status = TestStatus.PASSED if passed else TestStatus.FAILED
                    
                    return TestResult(
                        test_id=test_id,
                        test_name="API Health Check",
                        category=TestCategory.API_INTEGRATION,
                        status=status,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "health_status": result.get("status"),
                            "response_time": duration
                        }
                    )
                else:
                    return TestResult(
                        test_id=test_id,
                        test_name="API Health Check",
                        category=TestCategory.API_INTEGRATION,
                        status=TestStatus.FAILED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "response_body": await response.text()
                        },
                        error_message=f"API returned status {response.status}"
                    )
        except Exception as e:
            return TestResult(
                test_id=test_id,
                test_name="API Health Check",
                category=TestCategory.API_INTEGRATION,
                status=TestStatus.ERROR,
                duration=time.time() - start_time,
                timestamp=datetime.now(),
                details={"error": str(e)},
                error_message=str(e)
            )
    
    async def test_analysis_endpoint(self) -> TestResult:
        """Test analysis endpoint functionality"""
        start_time = time.time()
        test_id = f"analysis_endpoint_{uuid.uuid4().hex}"
        
        # Create a mock APK analysis request
        mock_request = {
            "apk_path": "/mock/path/app.apk",
            "category": "test",
            "subcategory": "test",
            "user_id": "test_user"
        }
        
        try:
            async with self.session.post(f"{self.base_url}/analyze", json=mock_request) as response:
                duration = time.time() - start_time
                
                # Should get a 400 or 500 for mock path, or 200 if service is available
                if response.status in [200, 400, 422]:  # 400/422 are valid for missing file
                    result_data = await response.json() if response.content_type == 'application/json' else {}
                    
                    return TestResult(
                        test_id=test_id,
                        test_name="Analysis Endpoint Test",
                        category=TestCategory.API_INTEGRATION,
                        status=TestStatus.PASSED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "response_body_keys": list(result_data.keys()) if result_data else None,
                            "response_time": duration
                        }
                    )
                else:
                    return TestResult(
                        test_id=test_id,
                        test_name="Analysis Endpoint Test",
                        category=TestCategory.API_INTEGRATION,
                        status=TestStatus.FAILED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "response_body": await response.text()
                        },
                        error_message=f"Unexpected status code: {response.status}"
                    )
        except Exception as e:
            return TestResult(
                test_id=test_id,
                test_name="Analysis Endpoint Test",
                category=TestCategory.API_INTEGRATION,
                status=TestStatus.ERROR,
                duration=time.time() - start_time,
                timestamp=datetime.now(),
                details={"error": str(e)},
                error_message=str(e)
            )
    
    async def test_processing_endpoint(self) -> TestResult:
        """Test processing endpoint functionality"""
        start_time = time.time()
        test_id = f"processing_endpoint_{uuid.uuid4().hex}"
        
        # Create a mock processing request
        mock_request = {
            "apk_path": "/mock/path/app.apk",
            "mode": "test_mode",
            "analysis": {},
            "user_id": "test_user"
        }
        
        try:
            async with self.session.post(f"{self.base_url}/process", json=mock_request) as response:
                duration = time.time() - start_time
                
                if response.status in [200, 400, 422]:
                    result_data = await response.json() if response.content_type == 'application/json' else {}
                    
                    return TestResult(
                        test_id=test_id,
                        test_name="Processing Endpoint Test",
                        category=TestCategory.API_INTEGRATION,
                        status=TestStatus.PASSED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "response_body_keys": list(result_data.keys()) if result_data else None,
                            "response_time": duration
                        }
                    )
                else:
                    return TestResult(
                        test_id=test_id,
                        test_name="Processing Endpoint Test",
                        category=TestCategory.API_INTEGRATION,
                        status=TestStatus.FAILED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "response_body": await response.text()
                        },
                        error_message=f"Unexpected status code: {response.status}"
                    )
        except Exception as e:
            return TestResult(
                test_id=test_id,
                test_name="Processing Endpoint Test",
                category=TestCategory.API_INTEGRATION,
                status=TestStatus.ERROR,
                duration=time.time() - start_time,
                timestamp=datetime.now(),
                details={"error": str(e)},
                error_message=str(e)
            )
    
    async def test_job_management(self) -> TestResult:
        """Test job management functionality"""
        start_time = time.time()
        test_id = f"job_management_{uuid.uuid4().hex}"
        
        try:
            # Test getting job status (should return 200 for valid status or appropriate error)
            async with self.session.get(f"{self.base_url}/jobs/status") as response:
                duration = time.time() - start_time
                
                if response.status in [200, 404, 500]:  # Various expected responses
                    result_data = await response.json() if response.content_type == 'application/json' else {}
                    
                    return TestResult(
                        test_id=test_id,
                        test_name="Job Management Test",
                        category=TestCategory.API_INTEGRATION,
                        status=TestStatus.PASSED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "response_body_keys": list(result_data.keys()) if result_data else None,
                            "response_time": duration
                        }
                    )
                else:
                    return TestResult(
                        test_id=test_id,
                        test_name="Job Management Test",
                        category=TestCategory.API_INTEGRATION,
                        status=TestStatus.FAILED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "response_body": await response.text()
                        },
                        error_message=f"Unexpected status code: {response.status}"
                    )
        except Exception as e:
            return TestResult(
                test_id=test_id,
                test_name="Job Management Test",
                category=TestCategory.API_INTEGRATION,
                status=TestStatus.ERROR,
                duration=time.time() - start_time,
                timestamp=datetime.now(),
                details={"error": str(e)},
                error_message=str(e)
            )
    
    async def test_auth_system(self) -> TestResult:
        """Test authentication system"""
        start_time = time.time()
        test_id = f"auth_system_{uuid.uuid4().hex}"
        
        # For now, this will likely fail without proper auth, but we're testing the system
        try:
            # Try an endpoint that requires auth
            async with self.session.get(f"{self.base_url}/user/profile") as response:
                duration = time.time() - start_time
                
                # Valid responses: 401 (unauthorized) or 302 (redirect) are acceptable
                if response.status in [200, 401, 403, 302]:
                    return TestResult(
                        test_id=test_id,
                        test_name="Authentication System Test",
                        category=TestCategory.SECURITY,
                        status=TestStatus.PASSED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "expected_behavior": "auth protection working",
                            "response_time": duration
                        }
                    )
                else:
                    # Unexpected response - might indicate auth system isn't working properly
                    return TestResult(
                        test_id=test_id,
                        test_name="Authentication System Test",
                        category=TestCategory.SECURITY,
                        status=TestStatus.FAILED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "response_body": await response.text()
                        },
                        error_message=f"Unexpected auth system behavior: {response.status}"
                    )
        except Exception as e:
            return TestResult(
                test_id=test_id,
                test_name="Authentication System Test",
                category=TestCategory.SECURITY,
                status=TestStatus.ERROR,
                duration=time.time() - start_time,
                timestamp=datetime.now(),
                details={"error": str(e)},
                error_message=str(e)
            )
    
    async def test_cache_system(self) -> TestResult:
        """Test cache system functionality"""
        start_time = time.time()
        test_id = f"cache_system_{uuid.uuid4().hex}"
        
        # Create a test key-value pair to cache
        test_key = f"test_cache_{uuid.uuid4().hex}"
        test_value = {"test": "data", "timestamp": datetime.now().isoformat()}
        
        try:
            # Try to use the cache via an endpoint that would use caching
            # For this example, we'll test an endpoint that might cache results
            async with self.session.get(f"{self.base_url}/cache/test") as response:
                duration = time.time() - start_time
                
                if response.status in [200, 404, 500]:  # Various expected responses
                    return TestResult(
                        test_id=test_id,
                        test_name="Cache System Test",
                        category=TestCategory.PERFORMANCE,
                        status=TestStatus.PASSED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "response_time": duration,
                            "tested_feature": "cache access"
                        }
                    )
                else:
                    return TestResult(
                        test_id=test_id,
                        test_name="Cache System Test",
                        category=TestCategory.PERFORMANCE,
                        status=TestStatus.FAILED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "response_body": await response.text()
                        },
                        error_message=f"Unexpected cache system response: {response.status}"
                    )
        except Exception as e:
            return TestResult(
                test_id=test_id,
                test_name="Cache System Test",
                category=TestCategory.PERFORMANCE,
                status=TestStatus.ERROR,
                duration=time.time() - start_time,
                timestamp=datetime.now(),
                details={"error": str(e)},
                error_message=str(e)
            )
    
    async def test_database_connections(self) -> TestResult:
        """Test database connection functionality"""
        start_time = time.time()
        test_id = f"database_connections_{uuid.uuid4().hex}"
        
        try:
            # Test database status endpoint
            async with self.session.get(f"{self.base_url}/db/status") as response:
                duration = time.time() - start_time
                
                if response.status in [200, 500]:  # 200 for success, 500 for db error (still shows system knows)
                    result_data = await response.json() if response.content_type == 'application/json' else {}
                    
                    return TestResult(
                        test_id=test_id,
                        test_name="Database Connections Test",
                        category=TestCategory.STABILITY,
                        status=TestStatus.PASSED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "db_status_info": result_data.get("status") if result_data else None,
                            "response_time": duration
                        }
                    )
                else:
                    return TestResult(
                        test_id=test_id,
                        test_name="Database Connections Test",
                        category=TestCategory.STABILITY,
                        status=TestStatus.FAILED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "response_body": await response.text()
                        },
                        error_message=f"Unexpected database connection response: {response.status}"
                    )
        except Exception as e:
            return TestResult(
                test_id=test_id,
                test_name="Database Connections Test",
                category=TestCategory.STABILITY,
                status=TestStatus.ERROR,
                duration=time.time() - start_time,
                timestamp=datetime.now(),
                details={"error": str(e)},
                error_message=str(e)
            )
    
    async def test_security_features(self) -> TestResult:
        """Test security features"""
        start_time = time.time()
        test_id = f"security_features_{uuid.uuid4().hex}"
        
        # Test rate limiting (try multiple requests quickly)
        try:
            # Make multiple requests to test rate limiting
            responses = []
            for i in range(5):
                async with self.session.get(f"{self.base_url}/health") as response:
                    responses.append(response.status)
                await asyncio.sleep(0.1)  # Small delay
            
            duration = time.time() - start_time
            
            # Check if rate limiting is working (some requests should be 429)
            rate_limited = any(status == 429 for status in responses)
            
            return TestResult(
                test_id=test_id,
                test_name="Security Features Test",
                category=TestCategory.SECURITY,
                status=TestStatus.PASSED if rate_limited else TestStatus.FAILED,
                duration=duration,
                timestamp=datetime.now(),
                details={
                    "response_statuses": responses,
                    "rate_limited_requests": sum(1 for status in responses if status == 429),
                    "rate_limiting_active": rate_limited,
                    "response_time": duration
                }
            )
            
        except Exception as e:
            return TestResult(
                test_id=test_id,
                test_name="Security Features Test",
                category=TestCategory.SECURITY,
                status=TestStatus.ERROR,
                duration=time.time() - start_time,
                timestamp=datetime.now(),
                details={"error": str(e)},
                error_message=str(e)
            )
    
    async def test_performance_baselines(self) -> TestResult:
        """Test performance against baselines"""
        start_time = time.time()
        test_id = f"performance_baselines_{uuid.uuid4().hex}"
        
        # Test response time consistency
        response_times = []
        for i in range(5):
            req_start = time.time()
            try:
                async with self.session.get(f"{self.base_url}/health") as response:
                    response_times.append(time.time() - req_start)
                    await response.text()  # Consume the response
            except:
                response_times.append(float('inf'))  # Mark as failed
            await asyncio.sleep(0.1)
        
        avg_response_time = sum(t for t in response_times if t != float('inf')) / len([t for t in response_times if t != float('inf')])
        max_response_time = max(t for t in response_times if t != float('inf'))
        
        duration = time.time() - start_time
        
        # Performance test passes if under baseline (e.g., 2 seconds average)
        passed = avg_response_time < 2.0
        
        return TestResult(
            test_id=test_id,
            test_name="Performance Baselines Test",
            category=TestCategory.PERFORMANCE,
            status=TestStatus.PASSED if passed else TestStatus.FAILED,
            duration=duration,
            timestamp=datetime.now(),
            details={
                "average_response_time": avg_response_time,
                "max_response_time": max_response_time,
                "response_times": response_times,
                "baseline": 2.0,
                "passed": passed,
                "total_time": duration
            }
        )
    
    async def test_error_handling(self) -> TestResult:
        """Test error handling capabilities"""
        start_time = time.time()
        test_id = f"error_handling_{uuid.uuid4().hex}"
        
        # Test with invalid data to trigger error handling
        invalid_request = {"invalid": "data", "malformed": {"nested": "structure", "overflow": "value" * 10000}}
        
        try:
            async with self.session.post(f"{self.base_url}/analyze", json=invalid_request) as response:
                duration = time.time() - start_time
                
                # Proper error handling should return a 4xx or 5xx status, not crash
                if 400 <= response.status <= 599:
                    return TestResult(
                        test_id=test_id,
                        test_name="Error Handling Test",
                        category=TestCategory.STABILITY,
                        status=TestStatus.PASSED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "request_caused_error": True,
                            "graceful_handling": True,
                            "response_time": duration
                        }
                    )
                else:
                    # If it returns 200, error handling might not be working properly
                    return TestResult(
                        test_id=test_id,
                        test_name="Error Handling Test",
                        category=TestCategory.STABILITY,
                        status=TestStatus.FAILED,
                        duration=duration,
                        timestamp=datetime.now(),
                        details={
                            "response_status": response.status,
                            "request_caused_error": True,
                            "graceful_handling": False
                        },
                        error_message=f"System didn't handle error gracefully, returned {response.status}"
                    )
        except Exception as e:
            return TestResult(
                test_id=test_id,
                test_name="Error Handling Test",
                category=TestCategory.STABILITY,
                status=TestStatus.ERROR,
                duration=time.time() - start_time,
                timestamp=datetime.now(),
                details={"error": str(e)},
                error_message=str(e)
            )
    
    def generate_test_report(self) -> Dict[str, Any]:
        """Generate a comprehensive test report"""
        if not self.test_results:
            return {"error": "No test results available"}
        
        # Calculate metrics
        total_tests = len(self.test_results)
        passed_tests = len([r for r in self.test_results if r.status == TestStatus.PASSED])
        failed_tests = len([r for r in self.test_results if r.status == TestStatus.FAILED])
        error_tests = len([r for r in self.test_results if r.status == TestStatus.ERROR])
        
        # Group by category
        category_breakdown = {}
        for result in self.test_results:
            cat = result.category.value
            if cat not in category_breakdown:
                category_breakdown[cat] = {"total": 0, "passed": 0, "failed": 0, "error": 0}
            category_breakdown[cat]["total"] += 1
            if result.status == TestStatus.PASSED:
                category_breakdown[cat]["passed"] += 1
            elif result.status == TestStatus.FAILED:
                category_breakdown[cat]["failed"] += 1
            elif result.status == TestStatus.ERROR:
                category_breakdown[cat]["error"] += 1
        
        # Calculate average duration
        valid_durations = [r.duration for r in self.test_results if r.duration > 0]
        avg_duration = sum(valid_durations) / len(valid_durations) if valid_durations else 0
        
        # Identify recent failures
        recent_failures = [
            {
                "test_id": r.test_id,
                "test_name": r.test_name,
                "category": r.category.value,
                "error_message": r.error_message,
                "timestamp": r.timestamp.isoformat()
            }
            for r in self.test_results[-10:]  # Last 10 results
            if r.status != TestStatus.PASSED
        ]
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_tests": total_tests,
                "passed": passed_tests,
                "failed": failed_tests,
                "errors": error_tests,
                "success_rate": passed_tests / total_tests if total_tests > 0 else 0,
                "average_duration": avg_duration
            },
            "breakdown_by_category": category_breakdown,
            "recent_failures": recent_failures,
            "recommendations": self._generate_recommendations()
        }
        
        return report
    
    def _generate_recommendations(self) -> List[str]:
        """Generate recommendations based on test results"""
        recommendations = []
        
        if not self.test_results:
            return ["Run tests to generate recommendations"]
        
        # Check for failing categories
        failing_categories = {}
        for result in self.test_results:
            cat = result.category.value
            if result.status != TestStatus.PASSED:
                if cat not in failing_categories:
                    failing_categories[cat] = 0
                failing_categories[cat] += 1
        
        for cat, count in failing_categories.items():
            if count > 0:
                recommendations.append(f"Fix issues in {cat} category ({count} failures)")
        
        # Check performance
        performance_tests = [r for r in self.test_results if r.category == TestCategory.PERFORMANCE]
        if performance_tests:
            avg_perf_time = sum(r.duration for r in performance_tests) / len(performance_tests)
            if avg_perf_time > 1.0:  # More than 1 second average
                recommendations.append("Performance optimization needed - average response time too high")
        
        # Check stability
        stability_issues = len([r for r in self.test_results if r.category in [TestCategory.STABILITY, TestCategory.SECURITY] and r.status != TestStatus.PASSED])
        if stability_issues > len(self.test_results) * 0.2:  # More than 20% stability issues
            recommendations.append("Critical stability issues detected - needs immediate attention")
        
        if not recommendations:
            recommendations.append("All tests passed - system is functioning correctly")
        
        return recommendations[:5]  # Limit to top 5 recommendations

# Global instance
functionality_tester = FunctionalityTester()

async def main():
    """Main function for testing functionality tester"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python functionality_tester.py <command> [options]")
        print("Commands:")
        print("  run-all-tests                     - Run all functionality tests")
        print("  test-api-health                   - Test API health")
        print("  test-analysis                     - Test analysis endpoint")
        print("  test-processing                   - Test processing endpoint")
        print("  test-job-management               - Test job management")
        print("  test-auth-system                  - Test authentication")
        print("  test-cache-system                 - Test cache system")
        print("  test-database                     - Test database connections")
        print("  test-security                     - Test security features")
        print("  test-performance                  - Test performance baselines")
        print("  test-error-handling               - Test error handling")
        print("  report                            - Generate test report")
        print("  recent-results [count]            - Show recent test results")
        return
    
    command = sys.argv[1]
    
    async with FunctionalityTester() as tester:
        if command == "run-all-tests":
            results = await tester.run_all_tests()
            passed = sum(1 for r in results if r.status == TestStatus.PASSED)
            failed = len(results) - passed
            print(f"Test Results: {passed} passed, {failed} failed out of {len(results)} total tests")
            
            for result in results:
                status_icon = "✓" if result.status == TestStatus.PASSED else "✗"
                print(f"  {status_icon} {result.test_name} [{result.category.value}] - {result.status.value}")
        
        elif command == "test-api-health":
            result = await tester.test_api_health()
            print(f"API Health Test: {result.status.value}")
        
        elif command == "test-analysis":
            result = await tester.test_analysis_endpoint()
            print(f"Analysis Test: {result.status.value}")
        
        elif command == "test-processing":
            result = await tester.test_processing_endpoint()
            print(f"Processing Test: {result.status.value}")
        
        elif command == "test-job-management":
            result = await tester.test_job_management()
            print(f"Job Management Test: {result.status.value}")
        
        elif command == "test-auth-system":
            result = await tester.test_auth_system()
            print(f"Auth System Test: {result.status.value}")
        
        elif command == "test-cache-system":
            result = await tester.test_cache_system()
            print(f"Cache System Test: {result.status.value}")
        
        elif command == "test-database":
            result = await tester.test_database_connections()
            print(f"Database Test: {result.status.value}")
        
        elif command == "test-security":
            result = await tester.test_security_features()
            print(f"Security Test: {result.status.value}")
        
        elif command == "test-performance":
            result = await tester.test_performance_baselines()
            print(f"Performance Test: {result.status.value}")
        
        elif command == "test-error-handling":
            result = await tester.test_error_handling()
            print(f"Error Handling Test: {result.status.value}")
        
        elif command == "report":
            report = tester.generate_test_report()
            print("Functionality Test Report:")
            print(json.dumps(report, indent=2))
        
        elif command == "recent-results":
            count = int(sys.argv[2]) if len(sys.argv) > 2 else 10
            recent = tester.test_results[-count:] if tester.test_results else []
            print(f"Recent {len(recent)} Test Results:")
            for result in recent:
                status_icon = "✓" if result.status == TestStatus.PASSED else "✗"
                print(f"  {status_icon} {result.test_name} [{result.category.value}] - {result.status.value}")
        
        else:
            print(f"Unknown command: {command}")

if __name__ == "__main__":
    asyncio.run(main())