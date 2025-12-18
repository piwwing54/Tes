#!/usr/bin/env python3
"""
💥 CYBER CRACK PRO - Crash Detector
System crash and stability detection for modified APKs
"""

import asyncio
import logging
import json
import os
import psutil
import subprocess
import tempfile
import zipfile
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
import aiohttp
import redis.asyncio as redis
from dataclasses import dataclass
from enum import Enum

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class CrashType(Enum):
    SEGFAULT = "segmentation_fault"
    OUT_OF_MEMORY = "out_of_memory"
    NULL_POINTER = "null_pointer"
    STACK_OVERFLOW = "stack_overflow"
    ACCESS_VIOLATION = "access_violation"
    DIVIDE_BY_ZERO = "divide_by_zero"
    DEADLOCK = "deadlock"
    TIMEOUT = "timeout"
    INTEGRITY_ERROR = "integrity_error"
    SECURITY_BYPASSED = "security_bypassed"

@dataclass
class CrashReport:
    """Crash report dataclass"""
    report_id: str
    apk_path: str
    crash_type: CrashType
    severity: str  # CRITICAL, HIGH, MEDIUM, LOW
    timestamp: str
    details: Dict[str, Any]
    reproduction_steps: List[str]
    estimated_fix_time: str
    status: str = "open"  # open, acknowledged, fixed, verified

class CrashDetector:
    """APK crash and instability detection system"""
    
    def __init__(self):
        self.redis_client = None
        self.crash_reports: List[CrashReport] = []
        self.crash_patterns = self._initialize_crash_patterns()
        self.max_retries = int(os.getenv("CRASH_DETECTION_RETRIES", "3"))
        self.timeout_seconds = int(os.getenv("CRASH_TIMEOUT_SECONDS", "30"))
        self.stats = {
            "total_crashes_detected": 0,
            "crashes_by_type": {},
            "severity_breakdown": {},
            "avg_fix_time": 0,
            "crash_rate": 0.0
        }
    
    async def initialize(self):
        """Initialize crash detector"""
        redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")
        self.redis_client = redis.from_url(redis_url, decode_responses=True)
        
        logger.info("💥 Crash detector initialized")
    
    def _initialize_crash_patterns(self) -> Dict[CrashType, List[str]]:
        """Initialize crash detection patterns"""
        return {
            CrashType.SEGFAULT: [
                "Segmentation fault",
                "sigsegv", 
                "access violation",
                "memory access error",
                "bus error"
            ],
            CrashType.OUT_OF_MEMORY: [
                "out of memory", 
                "oom", 
                "memory limit exceeded",
                "java.lang.OutOfMemoryError",
                "memory allocation failed"
            ],
            CrashType.NULL_POINTER: [
                "null pointer",
                "NullPointerException",
                "NPE",
                "attempt to read/write null",
                "address 0x0"
            ],
            CrashType.STACK_OVERFLOW: [
                "stack overflow",
                "stackoverflow",
                "too much recursion",
                "exceeded stack space",
                "java.lang.StackOverflowError"
            ],
            CrashType.ACCESS_VIOLATION: [
                "access violation",
                "AV",
                "cannot access memory at",
                "permission denied",
                "segmentation fault"
            ],
            CrashType.DEADLOCK: [
                "deadlock",
                "thread blocked",
                "waiting for lock",
                "cycle in dependency graph",
                "synchronization deadlock"
            ],
            CrashType.TIMEOUT: [
                "timeout",
                "exceeded time limit",
                "hang",
                "unresponsive",
                "not responding"
            ],
            CrashType.INTEGRITY_ERROR: [
                "integrity check failed",
                "checksum mismatch",
                "tampering detected",
                "corrupted file",
                "signature mismatch"
            ],
            CrashType.SECURITY_BYPASSED: [
                "security check bypassed",
                "protection removed",
                "certificate validation skipped",
                "root detection bypassed",
                "anti-debug disabled"
            ]
        }
    
    async def detect_crashes_in_apk(self, apk_path: str) -> Dict[str, Any]:
        """Comprehensive crash detection for APK"""
        results = {
            "crash_risk_detected": False,
            "crash_types_found": [],
            "crash_locations": [],
            "risk_score": 0,
            "stability_warnings": [],
            "recommended_actions": [],
            "crash_patterns": [],
            "safety_score": 0,
            "estimated_stability": "unknown"
        }
        
        logger.info(f"Detecting crashes in APK: {apk_path}")
        
        try:
            with tempfile.TemporaryDirectory() as temp_dir:
                # Extract APK
                with zipfile.ZipFile(apk_path, 'r') as zip_ref:
                    zip_ref.extractall(temp_dir)
                
                extracted_path = Path(temp_dir)
                
                # Analyze all files for crash-inducing patterns
                for root, dirs, files in os.walk(temp_dir):
                    for file in files:
                        if file.endswith(('.smali', '.java', '.xml', '.so')):
                            file_path = Path(root) / file
                            file_crash_patterns = await self._find_crash_patterns_in_file(file_path)
                            
                            if file_crash_patterns:
                                results["crash_patterns"].extend(file_crash_patterns)
                                
                                for pattern_info in file_crash_patterns:
                                    if pattern_info["crash_type"] not in results["crash_types_found"]:
                                        results["crash_types_found"].append(pattern_info["crash_type"])
                                    
                                    results["crash_locations"].append({
                                        "file": str(file_path.relative_to(extracted_path)),
                                        "pattern": pattern_info["pattern"],
                                        "type": pattern_info["crash_type"],
                                        "severity": pattern_info["severity"]
                                    })
        
            # Calculate risk score based on findings
            results["crash_risk_detected"] = len(results["crash_patterns"]) > 0
            results["risk_score"] = min(100, len(results["crash_patterns"]) * 10)
            
            # Generate safety score (inverse of risk)
            results["safety_score"] = max(0, 100 - results["risk_score"])
            
            # Classify estimated stability
            if results["safety_score"] >= 85:
                results["estimated_stability"] = "high"
            elif results["safety_score"] >= 60:
                results["estimated_stability"] = "medium"
            elif results["safety_score"] >= 30:
                results["estimated_stability"] = "low"
            else:
                results["estimated_stability"] = "critical"
            
            # Generate warnings and actions
            for crash_type in results["crash_types_found"]:
                warning_msg = self._get_crash_warning(crash_type.value)
                results["stability_warnings"].append(warning_msg)
                
                action = self._get_crash_action(crash_type.value)
                if action not in results["recommended_actions"]:
                    results["recommended_actions"].append(action)
        
        except Exception as e:
            logger.error(f"Error in crash detection: {e}")
            results["error"] = str(e)
        
        # Update statistics
        self.stats["total_crashes_detected"] = len(results["crash_patterns"])
        for crash_type in results["crash_types_found"]:
            crash_type_str = crash_type.value
            self.stats["crashes_by_type"][crash_type_str] = self.stats["crashes_by_type"].get(crash_type_str, 0) + 1
        
        return results
    
    async def _find_crash_patterns_in_file(self, file_path: Path) -> List[Dict[str, str]]:
        """Find crash patterns in a specific file"""
        patterns_found = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read().lower()
            
            # Check for each crash type pattern
            for crash_type, patterns in self.crash_patterns.items():
                for pattern in patterns:
                    if pattern.lower() in content:
                        # Determine severity based on crash type
                        severity = self._get_severity_for_crash_type(crash_type)
                        
                        patterns_found.append({
                            "pattern": pattern,
                            "crash_type": crash_type,
                            "severity": severity,
                            "file_path": str(file_path),
                            "context": self._find_context(content, pattern.lower())
                        })
        
        except Exception as e:
            logger.warning(f"Error reading file {file_path}: {e}")
        
        return patterns_found
    
    def _get_severity_for_crash_type(self, crash_type: CrashType) -> str:
        """Get appropriate severity for crash type"""
        severity_map = {
            CrashType.SEGFAULT: "CRITICAL",
            CrashType.OUT_OF_MEMORY: "HIGH",
            CrashType.NULL_POINTER: "HIGH",
            CrashType.STACK_OVERFLOW: "MEDIUM",
            CrashType.ACCESS_VIOLATION: "CRITICAL",
            CrashType.DEADLOCK: "HIGH",
            CrashType.TIMEOUT: "MEDIUM",
            CrashType.INTEGRITY_ERROR: "HIGH",
            CrashType.SECURITY_BYPASSED: "MEDIUM"
        }
        
        return severity_map.get(crash_type, "MEDIUM")
    
    def _find_context(self, content: str, pattern: str) -> str:
        """Find context around pattern occurrence"""
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if pattern in line:
                # Return 3 lines before, the matching line, and 3 lines after
                start = max(0, i-3)
                end = min(len(lines), i+4)
                return '\n'.join(lines[start:end])
        return "Context not found"
    
    def _get_crash_warning(self, crash_type: str) -> str:
        """Get warning message for crash type"""
        warnings = {
            "segmentation_fault": "⚠️ Segmentation fault possibility - app may crash unexpectedly",
            "out_of_memory": "⚠️ Memory issues detected - app may run out of memory",
            "null_pointer": "⚠️ Null pointer access possibility - app may crash on startup",
            "stack_overflow": "⚠️ Stack overflow risk - recursive calls may cause crashes",
            "access_violation": "⚠️ Memory access violation possible - app may terminate abruptly",
            "deadlock": "⚠️ Deadlock possibility - app may freeze or hang",
            "timeout": "⚠️ Timeout issues detected - app may become unresponsive",
            "integrity_error": "⚠️ Integrity errors - app may refuse to run on compromised devices",
            "security_bypassed": "⚠️ Security measures bypassed - may cause app instability"
        }
        
        return warnings.get(crash_type, f"⚠️ Potential issue detected: {crash_type}")
    
    def _get_crash_action(self, crash_type: str) -> str:
        """Get recommended action for crash type"""
        actions = {
            "segmentation_fault": "Add NULL pointer checks in native code",
            "out_of_memory": "Optimize memory allocation and implement proper cleanup",
            "null_pointer": "Implement proper null checks before object access",
            "stack_overflow": "Reduce recursion depth and optimize function calls",
            "access_violation": "Review memory access patterns and implement bounds checking",
            "deadlock": "Analyze synchronization and reduce lock contention", 
            "timeout": "Increase timeout thresholds and improve responsiveness",
            "integrity_error": "Implement proper integrity verification after modifications",
            "security_bypassed": "Add stability checks after security bypasses"
        }
        
        return actions.get(crash_type, "Review and optimize code for potential issues")
    
    async def simulate_runtime_crashes(self, apk_path: str) -> Dict[str, Any]:
        """Simulate runtime crash detection (in a real system, this would run the app)"""
        results = {
            "runtime_crash_simulation": {
                "success": True,
                "crash_found": False,
                "crash_types": [],
                "crash_likelihood": 0.0,
                "crash_scenarios": [],
                "recommended_fixes": []
            }
        }
        
        try:
            # This would actually install and run the APK in an emulator
            # For simulation, analyze the code for risky patterns
            
            with tempfile.TemporaryDirectory() as temp_dir:
                with zipfile.ZipFile(apk_path, 'r') as zip_ref:
                    zip_ref.extractall(temp_dir)
                
                # Analyze for risky operations that might cause runtime crashes
                crash_indicators = self._find_runtime_crash_indicators(Path(temp_dir))
                
                if crash_indicators:
                    results["runtime_crash_simulation"]["crash_found"] = True
                    results["runtime_crash_simulation"]["crash_types"] = list(set([ind["type"] for ind in crash_indicators]))
                    results["runtime_crash_simulation"]["crash_likelihood"] = min(1.0, len(crash_indicators) * 0.15)
                    
                    for indicator in crash_indicators:
                        scenario = {
                            "type": indicator["type"],
                            "location": indicator["location"],
                            "description": indicator["description"],
                            "likelihood": indicator["risk_level"]
                        }
                        results["runtime_crash_simulation"]["crash_scenarios"].append(scenario)
                        
                        if indicator["type"] not in results["runtime_crash_simulation"]["recommended_fixes"]:
                            fix = self._get_crash_fix(indicator["type"])
                            results["runtime_crash_simulation"]["recommended_fixes"].append(fix)
        
        except Exception as e:
            logger.error(f"Error in runtime crash simulation: {e}")
            results["runtime_crash_simulation"]["success"] = False
            results["runtime_crash_simulation"]["error"] = str(e)
        
        return results
    
    def _find_runtime_crash_indicators(self, extracted_path: Path) -> List[Dict[str, str]]:
        """Find indicators of runtime crashes in extracted APK"""
        indicators = []
        
        for root, dirs, files in os.walk(extracted_path):
            for file in files:
                if file.endswith('.smali'):
                    file_path = Path(root) / file
                    
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                    
                    # Look for risky operations
                    if "invoke-virtual" in content and "null" in content:
                        lines = content.split('\n')
                        for i, line in enumerate(lines):
                            if "invoke-virtual" in line and "null" in line:
                                indicators.append({
                                    "type": "null_pointer",
                                    "location": f"{file_path.name}:{i+1}",
                                    "description": f"Potential null pointer dereference at {line.strip()}",
                                    "risk_level": "HIGH"
                                })
                    
                    if "new-array" in content and "const/4 v0, 0x0" in content:
                        # Find where array is created with large size
                        import re
                        array_matches = re.findall(r'new-array (.*), (.*/), (.*)', content)
                        for match in array_matches:
                            if "const/16" in content or "const/high16" in content:
                                # May indicate large array allocation
                                indicators.append({
                                    "type": "out_of_memory",
                                    "location": f"{file_path.name}",
                                    "description": f"Potential large array allocation risk",
                                    "risk_level": "MEDIUM"
                                })
                    
                    # Look for infinite loops
                    if "goto" in content and "if-" in content:
                        # Complex control flow that might lead to hangs
                        indicators.append({
                            "type": "timeout",
                            "location": f"{file_path.name}",
                            "description": "Complex control flow - potential for timeouts or hangs",
                            "risk_level": "MEDIUM"
                        })
        
        return indicators
    
    def _get_crash_fix(self, crash_type: str) -> str:
        """Get fix recommendation for crash type"""
        fixes = {
            "segmentation_fault": "Add proper bounds checking and null pointer validation",
            "out_of_memory": "Implement memory management best practices and resource cleanup",
            "null_pointer": "Add null checks before object access and implement proper error handling",
            "stack_overflow": "Restructure recursive calls to use iterative approaches",
            "access_violation": "Review memory allocation/deallocation patterns",
            "deadlock": "Implement timeout-based locking and reduce lock scope",
            "timeout": "Add proper timeout handling and optimize performance",
            "integrity_error": "Verify all file operations after modifications",
            "security_bypassed": "Test functionality preservation after bypasses"
        }
        
        return fixes.get(crash_type, "Review code implementation for potential issues")
    
    async def generate_crash_report(self, apk_path: str, crash_analysis: Dict) -> CrashReport:
        """Generate comprehensive crash report"""
        report_id = f"crash_report_{hashlib.md5(apk_path.encode()).hexdigest()[:8]}_{int(time.time())}"
        
        # Determine primary crash type based on severity and frequency
        primary_crash_type = CrashType.SECURITY_BYPASSED  # Default
        if crash_analysis.get("crash_types_found"):
            # Use most severe crash type
            severity_order = ["CRITICAL", "HIGH", "MEDIUM", "LOW"]
            for severity in severity_order:
                for crash_type in crash_analysis["crash_types_found"]:
                    if crash_type.value in ["segmentation_fault", "access_violation", "out_of_memory"] and severity == "CRITICAL":
                        primary_crash_type = crash_type
                        break
                    elif crash_type.value in ["null_pointer", "deadlock"] and severity == "HIGH":
                        primary_crash_type = crash_type
                        break
        
        # Calculate estimated fix time based on crash severity
        fix_time_map = {
            CrashType.SEGFAULT: "30 mins - 2 hours",
            CrashType.OUT_OF_MEMORY: "15 mins - 1 hour", 
            CrashType.NULL_POINTER: "5 - 30 mins",
            CrashType.STACK_OVERFLOW: "10 - 45 mins",
            CrashType.ACCESS_VIOLATION: "20 mins - 1 hour",
            CrashType.DEADLOCK: "1 - 3 hours",
            CrashType.TIMEOUT: "10 - 30 mins",
            CrashType.INTEGRITY_ERROR: "5 - 20 mins",
            CrashType.SECURITY_BYPASSED: "5 - 15 mins"
        }
        
        estimated_fix_time = fix_time_map.get(primary_crash_type, "Variable")
        
        crash_report = CrashReport(
            report_id=report_id,
            apk_path=apk_path,
            crash_type=primary_crash_type,
            severity=self._get_severity_for_crash_type(primary_crash_type),
            timestamp=datetime.now().isoformat(),
            details={
                "total_crash_patterns": len(crash_analysis["crash_patterns"]),
                "crash_types_found": [ct.value for ct in crash_analysis["crash_types_found"]],
                "crash_locations": crash_analysis["crash_locations"],
                "risk_score": crash_analysis["risk_score"],
                "safety_score": crash_analysis["safety_score"],
                "estimated_stability": crash_analysis["estimated_stability"],
                "runtime_simulation": await self.simulate_runtime_crashes(apk_path)
            },
            reproduction_steps=[
                "1. Decompile APK",
                "2. Apply modifications",
                "3. Install modified APK",
                "4. Launch application",
                "5. Monitor for stability issues"
            ],
            estimated_fix_time=estimated_fix_time
        )
        
        # Store in Redis
        await self.redis_client.hset(f"crash_report:{report_id}", mapping={
            "apk_path": crash_report.apk_path,
            "crash_type": crash_report.crash_type.value,
            "severity": crash_report.severity,
            "timestamp": crash_report.timestamp,
            "details": json.dumps(crash_report.details),
            "estimated_fix_time": crash_report.estimated_fix_time,
            "status": crash_report.status
        })
        
        self.crash_reports.append(crash_report)
        
        # Maintain only last N reports
        if len(self.crash_reports) > 100:
            self.crash_reports = self.crash_reports[-100:]
        
        return crash_report
    
    async def get_crash_report(self, report_id: str) -> Optional[CrashReport]:
        """Get crash report by ID"""
        if self.redis_client:
            report_data = await self.redis_client.hgetall(f"crash_report:{report_id}")
            
            if report_data:
                # Reconstruct report object
                return CrashReport(
                    report_id=report_id,
                    apk_path=report_data["apk_path"],
                    crash_type=CrashType[report_data["crash_type"]],
                    severity=report_data["severity"],
                    timestamp=report_data["timestamp"],
                    details=json.loads(report_data["details"]),
                    reproduction_steps=[],  # Would need to store separately
                    estimated_fix_time=report_data["estimated_fix_time"],
                    status=report_data["status"]
                )
        
        # Search in memory cache
        for report in self.crash_reports:
            if report.report_id == report_id:
                return report
        
        return None
    
    async def get_system_crash_stats(self) -> Dict[str, Any]:
        """Get system-wide crash statistics"""
        stats = self.stats.copy()
        
        # Add runtime stats
        if self.redis_client:
            # Get recent crash reports
            recent_reports = await self.redis_client.keys("crash_report:*")
            stats["recent_crash_reports"] = len(recent_reports)
            
            # Calculate crash rate per 1000 APKs processed
            total_processed = await self.redis_client.get("stats:total_processed") or 0
            if total_processed > 0:
                stats["crash_rate"] = (stats["total_crashes_detected"] / int(total_processed)) * 1000
        
        return stats
    
    def create_crash_prevention_patches(self, crash_analysis: Dict) -> List[Dict[str, str]]:
        """Create patches to prevent crashes"""
        patches = []
        
        for crash_location in crash_analysis.get("crash_locations", []):
            crash_type = crash_location["type"].value
            
            if crash_type == "null_pointer":
                # Create patch to add null checks
                patches.append({
                    "type": "null_check_insertion",
                    "description": "Add null pointer check",
                    "location": crash_location["location"],
                    "patch_code": """
# Patch example: Add null check before potentially unsafe operation
if-eqz v0, :null_handled
# Continue with normal operation
:invoke_original_code
goto :end_null_check

:null_handled
# Handle null case safely
const/4 v1, 0x0
return v1

:end_null_check
                    """,
                    "severity": crash_location["severity"]
                })
            
            elif crash_type == "out_of_memory":
                # Create patch to handle memory allocation issues
                patches.append({
                    "type": "memory_management",
                    "description": "Add memory allocation safeguards",
                    "location": crash_location["location"],
                    "patch_code": """
# Patch example: Add memory allocation checks
:invoke_allocation
if-eqz v0, :allocation_failed
# Continue with allocated memory
goto :allocation_success

:allocation_failed
# Handle allocation failure gracefully
const/4 v0, 0x0
return v0

:allocation_success
# Continue with normal flow
                    """,
                    "severity": crash_location["severity"]
                })
            
            elif crash_type == "timeout":
                # Create patch to prevent hanging
                patches.append({
                    "type": "timeout_handling",
                    "description": "Add timeout and cancellation support",
                    "location": crash_location["location"], 
                    "patch_code": """
# Patch example: Add timeout to potentially hanging operations
invoke-static {timeout_params}, Ljava/util/concurrent/Executors;->newSingleThreadScheduledExecutor()Ljava/util/concurrent/ScheduledExecutorService;

# Schedule operation with timeout
invoke-interface {executor, callable, timeout, units}, Ljava/util/concurrent/ScheduledExecutorService;->schedule(Ljava/util/concurrent/Callable;JLjava/util/concurrent/TimeUnit;)Ljava/util/concurrent/ScheduledFuture;

# Handle timeout appropriately
                    """,
                    "severity": crash_location["severity"]
                })
        
        return patches

# Global instance
crash_detector = CrashDetector()

async def main():
    """Main function for testing crash detection"""
    import sys
    
    await crash_detector.initialize()
    
    if len(sys.argv) < 2:
        print("Usage: python crash_detector.py <command> [options]")
        print("Commands: detect, simulate, report, stats, generate-patches")
        return
    
    command = sys.argv[1]
    
    if command == "detect":
        if len(sys.argv) < 3:
            print("Usage: python crash_detector.py detect <apk_path>")
            return
        
        apk_path = sys.argv[2]
        result = await crash_detector.detect_crashes_in_apk(apk_path)
        print("Crash Detection Results:")
        print(json.dumps(result, indent=2))
    
    elif command == "simulate":
        if len(sys.argv) < 3:
            print("Usage: python crash_detector.py simulate <apk_path>")
            return
        
        apk_path = sys.argv[2]
        result = await crash_detector.simulate_runtime_crashes(apk_path)
        print("Runtime Crash Simulation:")
        print(json.dumps(result, indent=2))
    
    elif command == "report":
        if len(sys.argv) < 3:
            print("Usage: python crash_detector.py report <apk_path>")
            return
        
        apk_path = sys.argv[2]
        crash_analysis = await crash_detector.detect_crashes_in_apk(apk_path)
        report = await crash_detector.generate_crash_report(apk_path, crash_analysis)
        print(f"Generated crash report: {report.report_id}")
        print(json.dumps(asdict(report), indent=2))
    
    elif command == "stats":
        stats = await crash_detector.get_system_crash_stats()
        print("System Crash Statistics:")
        print(json.dumps(stats, indent=2))
    
    elif command == "generate-patches":
        if len(sys.argv) < 3:
            print("Usage: python crash_detector.py generate-patches <apk_path>")
            return
        
        apk_path = sys.argv[2]
        crash_analysis = await crash_detector.detect_crashes_in_apk(apk_path)
        patches = crash_detector.create_crash_prevention_patches(crash_analysis)
        
        print(f"Generated {len(patches)} crash prevention patches:")
        for i, patch in enumerate(patches, 1):
            print(f"{i}. {patch['type']}: {patch['description']}")
            print(f"   Location: {patch['location']}")
            print(f"   Severity: {patch['severity']}")
            print()
    
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    asyncio.run(main())