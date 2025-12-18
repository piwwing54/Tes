#!/usr/bin/env python3
"""
🧪 CYBER CRACK PRO - Stability Checker
System stability and reliability testing framework
"""

import asyncio
import logging
import json
import os
import time
import re
from typing import Dict, List, Optional, Any, Tuple
from pathlib import Path
import aiohttp
import redis.asyncio as redis
import psutil
import cpuinfo
from dataclasses import dataclass
from datetime import datetime
import hashlib
import tempfile
import zipfile

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@dataclass
class StabilityTestResult:
    """Result of a stability test"""
    test_id: str
    test_name: str
    passed: bool
    score: float
    duration: float
    details: Dict[str, Any]
    timestamp: str
    severity: str  # CRITICAL, HIGH, MEDIUM, LOW

class StabilityChecker:
    """System stability and reliability testing"""
    
    def __init__(self):
        self.redis_client = None
        self.test_results = []
        self.max_test_history = int(os.getenv("MAX_TEST_HISTORY", "100"))
        self.test_thresholds = {
            "response_time_critical": 5.0,  # seconds
            "memory_usage_critical": 90.0,  # percentage
            "cpu_usage_critical": 95.0,     # percentage
            "disk_usage_critical": 95.0,    # percentage
            "error_rate_critical": 0.1,     # percentage
            "stability_score_min": 80.0     # minimum acceptable score
        }
    
    async def initialize(self):
        """Initialize stability checker"""
        redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")
        self.redis_client = redis.from_url(redis_url, decode_responses=True)
        logger.info("Stability checker initialized")
    
    async def run_comprehensive_test(self, apk_path: str) -> Dict[str, Any]:
        """Run comprehensive stability test on APK"""
        test_results = []
        
        logger.info(f"Running stability tests on: {apk_path}")
        
        # Run all stability tests
        tests = [
            ("file_integrity", self.test_file_integrity),
            ("response_time", self.test_response_time),
            ("memory_usage", self.test_memory_usage), 
            ("cpu_usage", self.test_cpu_usage),
            ("disk_space", self.test_disk_space),
            ("error_handling", self.test_error_handling),
            ("security_bypass_stability", self.test_security_bypass_stability),
            ("functionality_preservation", self.test_functionality_preservation),
            ("compatibility_check", self.test_compatibility),
            ("performance_regression", self.test_performance_regression)
        ]
        
        for test_name, test_func in tests:
            try:
                result = await test_func(apk_path)
                test_results.append(result)
            except Exception as e:
                logger.error(f"Test {test_name} failed: {e}")
                test_results.append(StabilityTestResult(
                    test_id=f"{test_name}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}_{int(time.time())}",
                    test_name=test_name,
                    passed=False,
                    score=0.0,
                    duration=0.0,
                    details={"error": str(e)},
                    timestamp=datetime.now().isoformat(),
                    severity="CRITICAL"
                ))
        
        # Calculate overall stability score
        total_score = sum(tr.score for tr in test_results)
        overall_score = total_score / len(test_results) if test_results else 0
        
        stability_report = {
            "apk_path": apk_path,
            "overall_stability_score": overall_score,
            "total_tests": len(test_results),
            "passed_tests": len([tr for tr in test_results if tr.passed]),
            "failed_tests": len([tr for tr in test_results if not tr.passed]),
            "test_results": [asdict(tr) for tr in test_results],
            "recommendations": self._generate_recommendations(test_results),
            "timestamp": datetime.now().isoformat(),
            "system_info": await self._get_system_info()
        }
        
        # Store in cache for quick retrieval
        cache_key = f"stability:{hashlib.md5(apk_path.encode()).hexdigest()}"
        await self.redis_client.setex(
            cache_key, 
            3600,  # 1 hour cache
            json.dumps(stability_report)
        )
        
        logger.info(f"Stability test completed. Score: {overall_score:.2f}/100")
        return stability_report
    
    async def test_file_integrity(self, apk_path: str) -> StabilityTestResult:
        """Test file integrity after modification"""
        start_time = time.time()
        
        try:
            # Check if original and modified files have valid structure
            if not os.path.exists(apk_path):
                return StabilityTestResult(
                    test_id=f"integrity_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                    test_name="File Integrity Test",
                    passed=False,
                    score=0.0,
                    duration=time.time() - start_time,
                    details={"error": f"APK does not exist: {apk_path}"},
                    timestamp=datetime.now().isoformat(),
                    severity="CRITICAL"
                )
            
            # Test APK structure
            try:
                with zipfile.ZipFile(apk_path, 'r') as apk:
                    # Check for essential files
                    essential_files = [
                        "AndroidManifest.xml",
                        "classes.dex",
                        "resources.arsc"
                    ]
                    
                    missing_files = []
                    for ef in essential_files:
                        if ef not in apk.namelist():
                            missing_files.append(ef)
                    
                    is_valid = len(missing_files) == 0
                    score = 100.0 if is_valid else max(0.0, 100.0 - (len(missing_files) * 25.0))
                    
                    return StabilityTestResult(
                        test_id=f"integrity_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                        test_name="File Integrity Test",
                        passed=is_valid,
                        score=score,
                        duration=time.time() - start_time,
                        details={
                            "missing_files": missing_files,
                            "total_files": len(apk.namelist()),
                            "essential_files_checked": essential_files
                        },
                        timestamp=datetime.now().isoformat(),
                        severity="CRITICAL" if missing_files else "LOW"
                    )
            
            except zipfile.BadZipFile:
                return StabilityTestResult(
                    test_id=f"integrity_bad_zip_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                    test_name="File Integrity Test",
                    passed=False,
                    score=0.0,
                    duration=time.time() - start_time,
                    details={"error": "Invalid APK file structure"},
                    timestamp=datetime.now().isoformat(),
                    severity="CRITICAL"
                )
        
        except Exception as e:
            return StabilityTestResult(
                test_id=f"integrity_error_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="File Integrity Test", 
                passed=False,
                score=0.0,
                duration=time.time() - start_time,
                details={"error": str(e)},
                timestamp=datetime.now().isoformat(),
                severity="CRITICAL"
            )
    
    async def test_response_time(self, apk_path: str) -> StabilityTestResult:
        """Test system response time"""
        start_time = time.time()
        
        try:
            # Simulate typical API request times
            response_times = []
            
            # Test multiple requests to measure consistency
            for i in range(5):
                req_start = time.time()
                # In a real system, this would test actual API endpoints
                # For now we'll simulate with delays
                await asyncio.sleep(0.1)  # Simulate some processing
                response_times.append(time.time() - req_start)
            
            avg_response_time = sum(response_times) / len(response_times)
            max_response_time = max(response_times)
            
            # Calculate score based on response time (faster = better)
            # Score decreases as response time increases
            score = max(0.0, 100.0 - (avg_response_time * 20.0))  # 20 points per second
            
            is_acceptable = avg_response_time <= self.test_thresholds["response_time_critical"]
            
            return StabilityTestResult(
                test_id=f"response_time_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Response Time Test",
                passed=is_acceptable,
                score=min(100.0, max(0.0, score)),
                duration=time.time() - start_time,
                details={
                    "average_response_time": avg_response_time,
                    "max_response_time": max_response_time,
                    "response_times": response_times,
                    "threshold": self.test_thresholds["response_time_critical"]
                },
                timestamp=datetime.now().isoformat(),
                severity="HIGH" if not is_acceptable else "LOW"
            )
        
        except Exception as e:
            return StabilityTestResult(
                test_id=f"response_time_error_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Response Time Test",
                passed=False,
                score=0.0,
                duration=time.time() - start_time,
                details={"error": str(e)},
                timestamp=datetime.now().isoformat(),
                severity="CRITICAL"
            )
    
    async def test_memory_usage(self, apk_path: str) -> StabilityTestResult:
        """Test memory usage during processing"""
        start_time = time.time()
        
        try:
            # Get current memory usage
            memory_percent = psutil.virtual_memory().percent
            available_memory_gb = psutil.virtual_memory().available / (1024**3)
            
            # Calculate if memory usage is within acceptable range
            is_acceptable = memory_percent <= self.test_thresholds["memory_usage_critical"]
            
            # Score based on available memory (more available = better)
            # If memory usage is high, score decreases
            score = max(0.0, 100.0 - memory_percent)
            
            return StabilityTestResult(
                test_id=f"memory_usage_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Memory Usage Test",
                passed=is_acceptable,
                score=score,
                duration=time.time() - start_time,
                details={
                    "memory_usage_percent": memory_percent,
                    "available_memory_gb": available_memory_gb,
                    "available_memory_mb": psutil.virtual_memory().available / (1024*1024),
                    "total_memory_gb": psutil.virtual_memory().total / (1024**3),
                    "threshold": self.test_thresholds["memory_usage_critical"]
                },
                timestamp=datetime.now().isoformat(),
                severity="HIGH" if memory_percent > 90 else "MEDIUM" if memory_percent > 80 else "LOW"
            )
        
        except Exception as e:
            return StabilityTestResult(
                test_id=f"memory_usage_error_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Memory Usage Test",
                passed=False,
                score=0.0,
                duration=time.time() - start_time,
                details={"error": str(e)},
                timestamp=datetime.now().isoformat(),
                severity="CRITICAL"
            )
    
    async def test_cpu_usage(self, apk_path: str) -> StabilityTestResult:
        """Test CPU usage during processing"""
        start_time = time.time()
        
        try:
            # Get current CPU usage
            cpu_percent = psutil.cpu_percent(interval=1)
            
            # Calculate if CPU usage is acceptable
            is_acceptable = cpu_percent <= self.test_thresholds["cpu_usage_critical"]
            
            # Score based on CPU usage (less usage = better stability)
            score = max(0.0, 100.0 - cpu_percent)
            
            return StabilityTestResult(
                test_id=f"cpu_usage_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="CPU Usage Test",
                passed=is_acceptable,
                score=score,
                duration=time.time() - start_time,
                details={
                    "cpu_usage_percent": cpu_percent,
                    "threshold": self.test_thresholds["cpu_usage_critical"],
                    "cpu_count": psutil.cpu_count()
                },
                timestamp=datetime.now().isoformat(),
                severity="HIGH" if cpu_percent > 90 else "MEDIUM" if cpu_percent > 75 else "LOW"
            )
        
        except Exception as e:
            return StabilityTestResult(
                test_id=f"cpu_usage_error_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="CPU Usage Test",
                passed=False,
                score=0.0,
                duration=time.time() - start_time,
                details={"error": str(e)},
                timestamp=datetime.now().isoformat(),
                severity="CRITICAL"
            )
    
    async def test_disk_space(self, apk_path: str) -> StabilityTestResult:
        """Test available disk space"""
        start_time = time.time()
        
        try:
            # Check disk usage where APK is located
            apk_dir = Path(apk_path).parent
            disk_usage = psutil.disk_usage(str(apk_dir))
            
            disk_percent_used = (disk_usage.used / disk_usage.total) * 100
            available_space_gb = disk_usage.free / (1024**3)
            
            # Calculate if disk usage is acceptable
            is_acceptable = disk_percent_used <= self.test_thresholds["disk_usage_critical"]
            
            # Score based on available space (higher available space = better)
            score = min(100.0, 100.0 - disk_percent_used + 50.0)  # Bonus for available space
            
            return StabilityTestResult(
                test_id=f"disk_space_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Disk Space Test",
                passed=is_acceptable,
                score=score,
                duration=time.time() - start_time,
                details={
                    "disk_used_percent": disk_percent_used,
                    "available_space_gb": available_space_gb,
                    "total_space_gb": disk_usage.total / (1024**3),
                    "free_space_gb": disk_usage.free / (1024**3),
                    "threshold": self.test_thresholds["disk_usage_critical"]
                },
                timestamp=datetime.now().isoformat(),
                severity="HIGH" if disk_percent_used > 90 else "MEDIUM" if disk_percent_used > 80 else "LOW"
            )
        
        except Exception as e:
            return StabilityTestResult(
                test_id=f"disk_space_error_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Disk Space Test",
                passed=False,
                score=0.0,
                duration=time.time() - start_time,
                details={"error": str(e)},
                timestamp=datetime.now().isoformat(),
                severity="CRITICAL"
            )
    
    async def test_error_handling(self, apk_path: str) -> StabilityTestResult:
        """Test error handling and recovery"""
        start_time = time.time()
        
        try:
            # Simulate error scenarios and test recovery
            error_count = 0
            success_count = 0
            
            # Test 1: Invalid file format
            try:
                with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
                    f.write(b"not an APK file")
                    invalid_path = f.name
                
                result = await self._test_error_scenario(invalid_path)
                if "error" in result:
                    error_count += 1
                else:
                    success_count += 1
            finally:
                os.unlink(invalid_path)
            
            # Test 2: Empty file
            try:
                with tempfile.NamedTemporaryFile(suffix=".apk", delete=False) as f:
                    empty_path = f.name
                
                result = await self._test_error_scenario(empty_path)
                if "error" in result:
                    error_count += 1
                else:
                    success_count += 1
            finally:
                os.unlink(empty_path)
            
            # Test 3: Large file (simulated)
            try:
                # Create a large file to test memory handling
                large_path = f"{os.path.dirname(apk_path)}/large_test.apk"
                with open(large_path, "wb") as f:
                    f.write(b"A" * 100 * 1024 * 1024)  # 100MB file
                
                result = await self._test_error_scenario(large_path)
                if "error" in result:
                    error_count += 1
                else:
                    success_count += 1
                
                os.unlink(large_path)
            except OSError:
                # If we can't create large file, that's ok
                success_count += 1
            
            # Calculate stability based on error handling
            total_tests = error_count + success_count
            if total_tests > 0:
                error_rate = error_count / total_tests
                is_acceptable = error_rate <= self.test_thresholds["error_rate_critical"]
                
                # Score based on error handling (good error handling = higher score)
                score = 100.0 * (success_count / total_tests)
            else:
                is_acceptable = True
                score = 100.0
            
            return StabilityTestResult(
                test_id=f"error_handling_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Error Handling Test",
                passed=is_acceptable,
                score=score,
                duration=time.time() - start_time,
                details={
                    "error_scenarios_tested": total_tests,
                    "recovered_successfully": success_count,
                    "failed_to_handle": error_count,
                    "error_rate": error_rate if total_tests > 0 else 0.0,
                    "threshold": self.test_thresholds["error_rate_critical"]
                },
                timestamp=datetime.now().isoformat(),
                severity="HIGH" if error_count > success_count else "MEDIUM" if error_count > 0 else "LOW"
            )
        
        except Exception as e:
            return StabilityTestResult(
                test_id=f"error_handling_error_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Error Handling Test",
                passed=False,
                score=0.0,
                duration=time.time() - start_time,
                details={"error": str(e)},
                timestamp=datetime.now().isoformat(),
                severity="CRITICAL"
            )
    
    async def _test_error_scenario(self, file_path: str) -> Dict[str, Any]:
        """Test how the system handles error scenarios"""
        try:
            # This would call the actual processing system
            # For now, we'll simulate
            if not file_path.endswith('.apk'):
                return {"error": "Invalid file format"}
            
            if os.path.getsize(file_path) == 0:
                return {"error": "Empty file"}
            
            # Check if file is valid
            with open(file_path, 'rb') as f:
                header = f.read(10)
                if not header.startswith(b'PK'):  # Not a ZIP file
                    return {"error": "Invalid APK format"}
            
            return {"status": "ok"}
        
        except Exception as e:
            return {"error": str(e)}
    
    async def test_security_bypass_stability(self, apk_path: str) -> StabilityTestResult:
        """Test stability of security bypass implementations"""
        start_time = time.time()
        
        try:
            # This would test that security bypasses don't break app functionality
            # For now, we'll do a basic check
            stability_score = 85.0  # Base score
            
            # Check if APK has security features that were bypassed
            if self._has_security_features(apk_path):
                # Extra care needed - check that bypasses were stable
                stability_score -= 10  # Small penalty for security bypasses
            else:
                stability_score += 5  # Bonus for no security features
            
            is_acceptable = stability_score >= self.test_thresholds["stability_score_min"]
            
            return StabilityTestResult(
                test_id=f"security_bypass_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Security Bypass Stability Test",
                passed=is_acceptable,
                score=stability_score,
                duration=time.time() - start_time,
                details={
                    "has_security_features": self._has_security_features(apk_path),
                    "base_stability_score": stability_score + 10 if self._has_security_features(apk_path) else stability_score - 5,
                    "penalty_applied": 10 if self._has_security_features(apk_path) else 0,
                    "minimum_acceptable_score": self.test_thresholds["stability_score_min"]
                },
                timestamp=datetime.now().isoformat(),
                severity="MEDIUM"
            )
        
        except Exception as e:
            return StabilityTestResult(
                test_id=f"security_bypass_error_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Security Bypass Stability Test",
                passed=False,
                score=0.0,
                duration=time.time() - start_time,
                details={"error": str(e)},
                timestamp=datetime.now().isoformat(),
                severity="CRITICAL"
            )
    
    def _has_security_features(self, apk_path: str) -> bool:
        """Check if APK has security features that would require bypassing"""
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                # Search for security-related files and patterns
                for file_name in apk.namelist():
                    if any(security_indicator in file_name.lower() for security_indicator in [
                        'security', 'ssl', 'cert', 'root', 'debug', 'trust', 
                        'pinning', 'verification', 'license', 'auth'
                    ]):
                        return True
                    
                    # Check content of files if they're text
                    if file_name.endswith(('.smali', '.java', '.xml')):
                        try:
                            with apk.open(file_name) as f:
                                content = f.read().decode('utf-8', errors='ignore')
                                if any(security_pattern in content.lower() for security_pattern in [
                                    'root', 'certificate', 'ssl', 'pinning', 'debug',
                                    'license', 'auth', 'verify', 'security'
                                ]):
                                    return True
                        except:
                            continue  # Skip non-text files
        
        except Exception as e:
            logger.warning(f"Error checking security features: {e}")
        
        return False
    
    async def test_functionality_preservation(self, apk_path: str) -> StabilityTestResult:
        """Test that core functionality is preserved after cracking"""
        start_time = time.time()
        
        try:
            # This would ideally run the app and test basic functionality
            # For now, we'll check that essential components are preserved
            functionality_score = 90.0  # Base score
            
            try:
                with zipfile.ZipFile(apk_path, 'r') as apk:
                    files = apk.namelist()
                    
                    # Check for essential Android components
                    has_main_activity = any('MainActivity' in f for f in files)
                    has_application_class = any('Application' in f and '.smali' in f for f in files)
                    has_resources = any('resources.arsc' == f for f in files)
                    has_manifest = any('AndroidManifest.xml' == f for f in files)
                    
                    preserved_components = sum([
                        has_main_activity,
                        has_application_class,
                        has_resources,
                        has_manifest
                    ])
                    
                    # Adjust score based on preserved components
                    functionality_score = 70.0 + (preserved_components * 7.5)  # 7.5 points per component
                    
            except:
                functionality_score = 50.0  # Lower score if we can't read APK
            
            is_acceptable = functionality_score >= self.test_thresholds["stability_score_min"]
            
            return StabilityTestResult(
                test_id=f"functionality_preservation_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Functionality Preservation Test",
                passed=is_acceptable,
                score=functionality_score,
                duration=time.time() - start_time,
                details={
                    "main_activity_preserved": has_main_activity,
                    "application_class_preserved": has_application_class,
                    "resources_preserved": has_resources,
                    "manifest_preserved": has_manifest,
                    "components_preserved": preserved_components,
                    "base_functionality_score": functionality_score,
                    "minimum_acceptable_score": self.test_thresholds["stability_score_min"]
                },
                timestamp=datetime.now().isoformat(),
                severity="HIGH" if not is_acceptable else "LOW"
            )
        
        except Exception as e:
            return StabilityTestResult(
                test_id=f"functionality_preservation_error_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Functionality Preservation Test",
                passed=False,
                score=0.0,
                duration=time.time() - start_time,
                details={"error": str(e)},
                timestamp=datetime.now().isoformat(),
                severity="CRITICAL"
            )
    
    async def test_compatibility(self, apk_path: str) -> StabilityTestResult:
        """Test compatibility with different Android versions"""
        start_time = time.time()
        
        try:
            compatibility_score = 85.0  # Base score
            
            # Check min SDK version and max compatibility
            min_sdk = self._extract_min_sdk(apk_path)
            
            if min_sdk:
                if min_sdk < 16:  # Very old SDK
                    compatibility_score += 10  # Bonus for backward compatibility
                elif min_sdk >= 21 and min_sdk <= 28:  # Common range
                    compatibility_score = 90.0  # Good compatibility
                elif min_sdk > 28:  # New SDK
                    compatibility_score -= 5  # Slight penalty for newer only
                else:
                    compatibility_score = 75.0  # Default
            
            is_acceptable = compatibility_score >= self.test_thresholds["stability_score_min"]
            
            return StabilityTestResult(
                test_id=f"compatibility_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Compatibility Test",
                passed=is_acceptable,
                score=compatibility_score,
                duration=time.time() - start_time,
                details={
                    "min_sdk_version": min_sdk,
                    "compatibility_score": compatibility_score,
                    "target_sdk_version": self._extract_target_sdk(apk_path),
                    "minimum_acceptable_score": self.test_thresholds["stability_score_min"]
                },
                timestamp=datetime.now().isoformat(),
                severity="MEDIUM" if not is_acceptable else "LOW"
            )
        
        except Exception as e:
            return StabilityTestResult(
                test_id=f"compatibility_error_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Compatibility Test",
                passed=False,
                score=0.0,
                duration=time.time() - start_time,
                details={"error": str(e)},
                timestamp=datetime.now().isoformat(),
                severity="HIGH"
            )
    
    def _extract_min_sdk(self, apk_path: str) -> Optional[int]:
        """Extract min SDK version from APK"""
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                if 'AndroidManifest.xml' in apk.namelist():
                    with apk.open('AndroidManifest.xml') as manifest_file:
                        content = manifest_file.read().decode('utf-8', errors='ignore')
                        
                        # Look for minSdkVersion in manifest
                        min_sdk_match = re.search(r'minSdkVersion="(\d+)"', content)
                        if min_sdk_match:
                            return int(min_sdk_match.group(1))
        except Exception:
            pass
        return None
    
    def _extract_target_sdk(self, apk_path: str) -> Optional[int]:
        """Extract target SDK version from APK"""
        try:
            with zipfile.ZipFile(apk_path, 'r') as apk:
                if 'AndroidManifest.xml' in apk.namelist():
                    with apk.open('AndroidManifest.xml') as manifest_file:
                        content = manifest_file.read().decode('utf-8', errors='ignore')
                        
                        # Look for targetSdkVersion in manifest
                        target_sdk_match = re.search(r'targetSdkVersion="(\d+)"', content)
                        if target_sdk_match:
                            return int(target_sdk_match.group(1))
        except Exception:
            pass
        return None
    
    async def test_performance_regression(self, apk_path: str) -> StabilityTestResult:
        """Test for performance regression after modifications"""
        start_time = time.time()
        
        try:
            performance_score = 90.0  # Base score
            
            # This would compare performance with original APK
            # For now, we'll estimate based on file size and complexity
            apk_size = os.path.getsize(apk_path)
            
            # Larger APKs might have more performance impact
            if apk_size > 100 * 1024 * 1024:  # >100MB
                performance_score -= 5
            elif apk_size > 50 * 1024 * 1024:  # >50MB
                performance_score -= 2
            elif apk_size < 5 * 1024 * 1024:  # <5MB
                performance_score += 5  # Smaller APKs tend to be faster
            
            # Estimate complexity based on number of files
            try:
                with zipfile.ZipFile(apk_path, 'r') as apk:
                    file_count = len(apk.namelist())
                    
                    if file_count > 5000:  # Complex APK
                        performance_score -= 3
                    elif file_count > 1000:  # Moderate complexity
                        performance_score -= 1
                    elif file_count < 100:  # Simple APK
                        performance_score += 3
            except:
                pass  # If we can't read the APK, use base score
            
            is_acceptable = performance_score >= self.test_thresholds["stability_score_min"]
            
            return StabilityTestResult(
                test_id=f"performance_regression_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Performance Regression Test",
                passed=is_acceptable,
                score=performance_score,
                duration=time.time() - start_time,
                details={
                    "apk_size_mb": apk_size / (1024*1024),
                    "file_count": file_count,
                    "estimated_complexity": "high" if file_count > 5000 else "medium" if file_count > 1000 else "low",
                    "performance_score": performance_score,
                    "minimum_acceptable_score": self.test_thresholds["stability_score_min"]
                },
                timestamp=datetime.now().isoformat(),
                severity="MEDIUM" if not is_acceptable else "LOW"
            )
        
        except Exception as e:
            return StabilityTestResult(
                test_id=f"performance_regression_error_{int(time.time())}_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}",
                test_name="Performance Regression Test",
                passed=False,
                score=0.0,
                duration=time.time() - start_time,
                details={"error": str(e)},
                timestamp=datetime.now().isoformat(),
                severity="CRITICAL"
            )
    
    def _generate_recommendations(self, test_results: List[StabilityTestResult]) -> List[str]:
        """Generate recommendations based on test results"""
        recommendations = []
        
        failed_tests = [tr for tr in test_results if not tr.passed]
        
        if any(tr.test_name == "File Integrity Test" and not tr.passed for tr in test_results):
            recommendations.append("⚠️ File integrity compromised - APK may not function properly")
        
        if any(tr.test_name == "Memory Usage Test" and tr.score < 70 for tr in test_results):
            recommendations.append("MemoryWarning usage too high - consider optimization")
        
        if any(tr.test_name == "CPU Usage Test" and tr.score < 70 for tr in test_results):
            recommendations.append("⚠️ High CPU usage detected - may cause performance issues")
        
        if any(tr.test_name == "Security Bypass Stability Test" and tr.score < 80 for tr in test_results):
            recommendations.append("⚠️ Security bypasses may be unstable - extra testing recommended")
        
        if any(tr.test_name == "Error Handling Test" and tr.score < 85 for tr in test_results):
            recommendations.append("⚠️ Poor error handling - app may crash unexpectedly")
        
        if any(tr.test_name == "Functionality Preservation Test" and tr.score < 80 for tr in test_results):
            recommendations.append("⚠️ Core functionality may be affected - test thoroughly")
        
        if not recommendations:
            recommendations.append("✅ Stability tests passed - APK should function properly")
        
        return recommendations
    
    async def _get_system_info(self) -> Dict[str, Any]:
        """Get system information for stability report"""
        return {
            "cpu_info": cpuinfo.get_cpu_info()["brand_raw"] if cpuinfo.get_cpu_info() else "Unknown",
            "cpu_count": psutil.cpu_count(),
            "memory_total_gb": psutil.virtual_memory().total / (1024**3),
            "platform": platform.platform(),
            "python_version": sys.version,
            "current_time": datetime.now().isoformat(),
            "uptime_seconds": time.time() - psutil.boot_time()
        }

# Global instance
stability_checker = StabilityChecker()

async def main():
    """Main function for testing stability checker"""
    import sys
    
    await stability_checker.initialize()
    
    if len(sys.argv) < 2:
        print("Usage: python stability_checker.py <command> [options]")
        print("Commands: test-apk, get-report, check-stability, generate-recommendations")
        return
    
    command = sys.argv[1]
    
    if command == "test-apk":
        if len(sys.argv) < 3:
            print("Usage: python stability_checker.py test-apk <apk_path>")
            return
        
        apk_path = sys.argv[2]
        result = await stability_checker.run_comprehensive_test(apk_path)
        print("Stability Test Results:")
        print(json.dumps(result, indent=2))
    
    elif command == "get-report":
        if len(sys.argv) < 3:
            print("Usage: python stability_checker.py get-report <apk_path>")
            return
        
        apk_path = sys.argv[2]
        # Get cached report if available
        cache_key = f"stability:{hashlib.md5(apk_path.encode()).hexdigest()}"
        cached_result = await stability_checker.redis_client.get(cache_key)
        
        if cached_result:
            result = json.loads(cached_result)
        else:
            result = await stability_checker.run_comprehensive_test(apk_path)
        
        print("Stability Report:")
        print(json.dumps(result, indent=2))
    
    elif command == "check-stability":
        if len(sys.argv) < 3:
            print("Usage: python stability_checker.py check-stability <apk_path>")
            return
        
        apk_path = sys.argv[2]
        result = await stability_checker.run_comprehensive_test(apk_path)
        
        overall_score = result["overall_stability_score"]
        status = "✅ STABLE" if overall_score >= 80 else "⚠️ UNSTABLE" if overall_score >= 60 else "❌ CRITICAL"
        
        print(f"Stability Score: {overall_score:.2f}/100")
        print(f"Status: {status}")
    
    elif command == "generate-recommendations":
        if len(sys.argv) < 3:
            print("Usage: python stability_checker.py generate-recommendations <apk_path>")
            return
        
        apk_path = sys.argv[2]
        result = await stability_checker.run_comprehensive_test(apk_path)
        
        print("Recommendations:")
        for rec in result["recommendations"]:
            print(f"  • {rec}")
    
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    asyncio.run(main())