#!/usr/bin/env python3
"""
🧪 CYBER CRACK PRO - Security Tester
Comprehensive security testing for vulnerabilities and penetration testing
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
import base64
import re
from urllib.parse import urljoin, urlparse
import ssl
import socket

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class SecurityTestType(Enum):
    SQL_INJECTION = "sql_injection"
    XSS = "xss"
    CSRF = "csrf"
    AUTH_BYPASS = "auth_bypass"
    INSECURE_DESERIALIZATION = "insecure_deserialization"
    WEAK_CRYPTO = "weak_crypto"
    OPEN_REDIRECT = "open_redirect"
    SSRF = "ssrf"
    BUFFER_OVERFLOW = "buffer_overflow"
    INFO_DISCLOSURE = "info_disclosure"

class SecuritySeverity(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class SecurityTestResult:
    """Result of a security test"""
    test_id: str
    test_type: SecurityTestType
    severity: SecuritySeverity
    passed: bool
    evidence: str
    details: Dict[str, Any]
    timestamp: datetime
    cvss_score: Optional[float] = None

class SecurityTester:
    """Comprehensive security testing system"""
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.test_results: List[SecurityTestResult] = []
        self.session = None
        
        # Security payloads and patterns
        self.sql_payloads = [
            "' OR '1'='1",
            "' OR '1'='1' --",
            "'; DROP TABLE users; --",
            "' UNION SELECT NULL, NULL, NULL --",
            "admin'--",
        ]
        
        self.xss_payloads = [
            "<script>alert('XSS')</script>",
            "javascript:alert('XSS')",
            "<img src=x onerror=alert('XSS')>",
            "<svg onload=alert('XSS')>",
            "'\"><script>alert('XSS')</script>",
        ]
        
        self.csrf_patterns = [
            "csrf",
            "CSRF",
            "anticsrf",
            "anticsrf_token",
        ]
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def run_comprehensive_security_tests(self) -> List[SecurityTestResult]:
        """Run all security tests"""
        logger.info("Starting comprehensive security testing...")
        
        all_tests = [
            self.test_sql_injection,
            self.test_xss_vulnerabilities,
            self.test_auth_bypass,
            self.test_csrf_protection,
            self.test_rate_limiting,
            self.test_input_validation,
            self.test_error_handling,
            self.test_security_headers,
            self.test_ssl_configuration,
            self.test_api_endpoint_security
        ]
        
        results = []
        for test_func in all_tests:
            try:
                test_results = await test_func()
                results.extend(test_results)
                self.test_results.extend(test_results)
            except Exception as e:
                logger.error(f"Error running security test {test_func.__name__}: {e}")
                # Create a failed test result
                error_result = SecurityTestResult(
                    test_id=f"error_{test_func.__name__}_{int(time.time())}",
                    test_type=SecurityTestType.INFO_DISCLOSURE,  # Generic type for errors
                    severity=SecuritySeverity.HIGH,
                    passed=False,
                    evidence=f"Test execution error: {str(e)}",
                    details={"error": str(e), "test_function": test_func.__name__},
                    timestamp=datetime.now()
                )
                results.append(error_result)
                self.test_results.append(error_result)
        
        logger.info(f"Security testing completed: {len([r for r in results if not r.passed])} vulnerabilities found")
        return results
    
    async def test_sql_injection(self) -> List[SecurityTestResult]:
        """Test for SQL injection vulnerabilities"""
        results = []
        
        # Test various endpoints with SQL injection payloads
        endpoints_to_test = ["/api/users", "/api/search", "/api/login"]
        
        for endpoint in endpoints_to_test:
            for payload in self.sql_payloads:
                try:
                    # Try different parameter names
                    params = {
                        "id": payload,
                        "user": payload,
                        "search": payload
                    }
                    
                    async with self.session.get(f"{self.base_url}{endpoint}", params=params) as response:
                        response_text = await response.text()
                        
                        # Check for SQL error indicators
                        sql_errors = [
                            "sql", "mysql", "sqlite", "postgresql", "oracle",
                            "syntax error", "unexpected", "error in your sql",
                            "driver", "database", "ORA-", "SQLSTATE"
                        ]
                        
                        has_sql_error = any(error.lower() in response_text.lower() for error in sql_errors)
                        
                        if has_sql_error or response.status >= 500:  # Internal server error
                            result = SecurityTestResult(
                                test_id=f"sql_injection_{endpoint.replace('/', '_')}_{int(time.time())}",
                                test_type=SecurityTestType.SQL_INJECTION,
                                severity=SecuritySeverity.CRITICAL,
                                passed=False,
                                evidence=f"Potential SQL injection at {endpoint} with payload: {payload}",
                                details={
                                    "endpoint": endpoint,
                                    "payload": payload,
                                    "status_code": response.status,
                                    "response_snippet": response_text[:200] if response_text else "No response"
                                },
                                timestamp=datetime.now(),
                                cvss_score=9.8  # Critical CVSS score
                            )
                            results.append(result)
                        else:
                            # If no error, the test passed for this payload
                            results.append(SecurityTestResult(
                                test_id=f"sql_injection_{endpoint.replace('/', '_')}_{hash(payload)}",
                                test_type=SecurityTestType.SQL_INJECTION,
                                severity=SecuritySeverity.LOW,
                                passed=True,
                                evidence="No SQL injection vulnerability detected",
                                details={
                                    "endpoint": endpoint,
                                    "payload": payload,
                                    "status_code": response.status
                                },
                                timestamp=datetime.now()
                            ))
                
                except Exception as e:
                    logger.warning(f"Error testing SQL injection on {endpoint}: {e}")
        
        return results
    
    async def test_xss_vulnerabilities(self) -> List[SecurityTestResult]:
        """Test for XSS vulnerabilities"""
        results = []
        
        # Test various endpoints with XSS payloads
        endpoints_to_test = ["/api/search", "/api/user/profile", "/api/message"]
        
        for endpoint in endpoints_to_test:
            for payload in self.xss_payloads:
                try:
                    # Test GET parameters
                    params = {"q": payload, "search": payload, "input": payload}
                    async with self.session.get(f"{self.base_url}{endpoint}", params=params) as response:
                        response_text = await response.text()
                        
                        # Check if payload is reflected in response
                        if payload in response_text:
                            result = SecurityTestResult(
                                test_id=f"xss_{endpoint.replace('/', '_')}_{int(time.time())}",
                                test_type=SecurityTestType.XSS,
                                severity=SecuritySeverity.HIGH,
                                passed=False,
                                evidence=f"XSS payload reflected in {endpoint}: {payload}",
                                details={
                                    "endpoint": endpoint,
                                    "payload": payload,
                                    "response_snippet": response_text[:300] if response_text else "No response"
                                },
                                timestamp=datetime.now(),
                                cvss_score=7.2
                            )
                            results.append(result)
                        else:
                            results.append(SecurityTestResult(
                                test_id=f"xss_{endpoint.replace('/', '_')}_{hash(payload)}",
                                test_type=SecurityTestType.XSS,
                                severity=SecuritySeverity.LOW,
                                passed=True,
                                evidence="No XSS vulnerability detected",
                                details={
                                    "endpoint": endpoint,
                                    "payload": payload,
                                    "status_code": response.status
                                },
                                timestamp=datetime.now()
                            ))
                
                except Exception as e:
                    logger.warning(f"Error testing XSS on {endpoint}: {e}")
        
        return results
    
    async def test_auth_bypass(self) -> List[SecurityTestResult]:
        """Test for authentication bypass vulnerabilities"""
        results = []
        
        # Test protected endpoints without authentication
        protected_endpoints = ["/api/admin", "/api/user/settings", "/api/profile"]
        
        for endpoint in protected_endpoints:
            try:
                async with self.session.get(f"{self.base_url}{endpoint}") as response:
                    # If we get 200 instead of 401/403, there might be an auth bypass
                    if response.status == 200:
                        content = await response.text()
                        # Check if response contains sensitive information
                        sensitive_patterns = [
                            "admin", "password", "secret", "token", "api_key",
                            "user_list", "config", "database"
                        ]
                        contains_sensitive = any(pattern in content.lower() for pattern in sensitive_patterns)
                        
                        if contains_sensitive:
                            result = SecurityTestResult(
                                test_id=f"auth_bypass_{endpoint.replace('/', '_')}_{int(time.time())}",
                                test_type=SecurityTestType.AUTH_BYPASS,
                                severity=SecuritySeverity.CRITICAL,
                                passed=False,
                                evidence=f"Authentication bypass detected at {endpoint}",
                                details={
                                    "endpoint": endpoint,
                                    "status_code": response.status,
                                    "contains_sensitive_info": True,
                                    "response_snippet": content[:200]
                                },
                                timestamp=datetime.now(),
                                cvss_score=9.1
                            )
                            results.append(result)
                        else:
                            # Got 200 but no sensitive data, might still be an issue
                            results.append(SecurityTestResult(
                                test_id=f"auth_bypass_check_{endpoint.replace('/', '_')}_{int(time.time())}",
                                test_type=SecurityTestType.AUTH_BYPASS,
                                severity=SecuritySeverity.MEDIUM,
                                passed=False,
                                evidence=f"Unexpected 200 status for protected endpoint {endpoint}",
                                details={
                                    "endpoint": endpoint,
                                    "status_code": response.status
                                },
                                timestamp=datetime.now()
                            ))
                    else:
                        # Proper auth response (401, 403, etc.)
                        results.append(SecurityTestResult(
                            test_id=f"auth_protection_{endpoint.replace('/', '_')}_{int(time.time())}",
                            test_type=SecurityTestType.AUTH_BYPASS,
                            severity=SecuritySeverity.LOW,
                            passed=True,
                            evidence=f"Authentication properly enforced on {endpoint}",
                            details={
                                "endpoint": endpoint,
                                "status_code": response.status
                            },
                            timestamp=datetime.now()
                        ))
            
            except Exception as e:
                logger.warning(f"Error testing auth bypass on {endpoint}: {e}")
        
        return results
    
    async def test_csrf_protection(self) -> List[SecurityTestResult]:
        """Test for CSRF protection"""
        results = []
        
        # Test state-changing endpoints (POST, PUT, DELETE)
        endpoints_to_test = ["/api/user/update", "/api/settings/save", "/api/profile/edit"]
        
        for endpoint in endpoints_to_test:
            try:
                # Try to make state-changing request without CSRF token
                data = {"test": "data", "update": "value"}
                
                async with self.session.post(f"{self.base_url}{endpoint}", json=data) as response:
                    response_text = await response.text()
                    
                    # Look for CSRF protection indicators
                    has_csrf_protection = any(pattern.lower() in response_text.lower() for pattern in self.csrf_patterns)
                    
                    # If no CSRF protection indicators and status is 200, it might be vulnerable
                    if not has_csrf_protection and response.status == 200:
                        result = SecurityTestResult(
                            test_id=f"csrf_{endpoint.replace('/', '_')}_{int(time.time())}",
                            test_type=SecurityTestType.CSRF,
                            severity=SecuritySeverity.HIGH,
                            passed=False,
                            evidence=f"Possible CSRF vulnerability at {endpoint} - no CSRF protection detected",
                            details={
                                "endpoint": endpoint,
                                "status_code": response.status,
                                "csrf_indicators_found": False
                            },
                            timestamp=datetime.now(),
                            cvss_score=6.8
                        )
                        results.append(result)
                    else:
                        results.append(SecurityTestResult(
                            test_id=f"csrf_protected_{endpoint.replace('/', '_')}_{int(time.time())}",
                            test_type=SecurityTestType.CSRF,
                            severity=SecuritySeverity.LOW,
                            passed=True,
                            evidence=f"CSRF protection appears to be in place for {endpoint}",
                            details={
                                "endpoint": endpoint,
                                "status_code": response.status,
                                "csrf_indicators_found": has_csrf_protection
                            },
                            timestamp=datetime.now()
                        ))
            
            except Exception as e:
                logger.warning(f"Error testing CSRF on {endpoint}: {e}")
        
        return results
    
    async def test_rate_limiting(self) -> List[SecurityTestResult]:
        """Test API rate limiting"""
        results = []
        
        try:
            # Make multiple rapid requests to test rate limiting
            start_time = time.time()
            response_codes = []
            
            for i in range(20):  # Make 20 requests
                async with self.session.get(f"{self.base_url}/health") as response:
                    response_codes.append(response.status)
                    await response.text()  # Consume response
                    await asyncio.sleep(0.01)  # Small delay
            
            total_time = time.time() - start_time
            
            # Check if rate limiting is working (should return 429 for some requests)
            rate_limited_requests = [code for code in response_codes if code == 429]
            normal_requests = [code for code in response_codes if code == 200]
            
            if len(rate_limited_requests) == 0:
                # No rate limiting detected
                result = SecurityTestResult(
                    test_id=f"rate_limiting_none_{int(time.time())}",
                    test_type=SecurityTestType.INFO_DISCLOSURE,
                    severity=SecuritySeverity.MEDIUM,
                    passed=False,
                    evidence="No rate limiting detected - API allows unlimited requests",
                    details={
                        "total_requests": len(response_codes),
                        "rate_limited_requests": len(rate_limited_requests),
                        "normal_requests": len(normal_requests),
                        "total_time": total_time,
                        "response_codes": response_codes
                    },
                    timestamp=datetime.now(),
                    cvss_score=5.3
                )
                results.append(result)
            else:
                # Rate limiting is working
                results.append(SecurityTestResult(
                    test_id=f"rate_limiting_active_{int(time.time())}",
                    test_type=SecurityTestType.INFO_DISCLOSURE,
                    severity=SecuritySeverity.LOW,
                    passed=True,
                    evidence="Rate limiting is properly implemented",
                    details={
                        "total_requests": len(response_codes),
                        "rate_limited_requests": len(rate_limited_requests),
                        "normal_requests": len(normal_requests),
                        "total_time": total_time
                    },
                    timestamp=datetime.now()
                ))
        
        except Exception as e:
            logger.error(f"Error testing rate limiting: {e}")
            results.append(SecurityTestResult(
                test_id=f"rate_limiting_error_{int(time.time())}",
                test_type=SecurityTestType.INFO_DISCLOSURE,
                severity=SecuritySeverity.HIGH,
                passed=False,
                evidence=f"Error testing rate limiting: {str(e)}",
                details={"error": str(e)},
                timestamp=datetime.now()
            ))
        
        return results
    
    async def test_input_validation(self) -> List[SecurityTestResult]:
        """Test input validation for various security issues"""
        results = []
        
        # Test for buffer overflow with very long inputs
        endpoints_to_test = ["/api/search", "/api/user/update", "/api/message"]
        
        for endpoint in endpoints_to_test:
            try:
                # Test with very long input
                long_input = "A" * 10000  # 10KB string
                malicious_input = "<script>evil</script>"
                
                # Test with JSON data
                data = {
                    "input": long_input,
                    "malicious": malicious_input,
                    "normal": "valid_input"
                }
                
                async with self.session.post(f"{self.base_url}{endpoint}", json=data) as response:
                    response_text = await response.text()
                    status_code = response.status
                    
                    # Check for potential vulnerabilities
                    has_malicious_reflection = malicious_input in response_text
                    status_indicates_vulnerability = status_code >= 500  # Server error
                    
                    if has_malicious_reflection:
                        result = SecurityTestResult(
                            test_id=f"input_validation_xss_{endpoint.replace('/', '_')}_{int(time.time())}",
                            test_type=SecurityTestType.XSS,
                            severity=SecuritySeverity.HIGH,
                            passed=False,
                            evidence=f"Input validation bypass with XSS payload in {endpoint}",
                            details={
                                "endpoint": endpoint,
                                "status_code": status_code,
                                "malicious_reflection": True,
                                "response_snippet": response_text[:200]
                            },
                            timestamp=datetime.now(),
                            cvss_score=7.5
                        )
                        results.append(result)
                    elif status_indicates_vulnerability:
                        result = SecurityTestResult(
                            test_id=f"input_validation_overflow_{endpoint.replace('/', '_')}_{int(time.time())}",
                            test_type=SecurityTestType.BUFFER_OVERFLOW,
                            severity=SecuritySeverity.HIGH,
                            passed=False,
                            evidence=f"Potential buffer overflow at {endpoint} (status: {status_code})",
                            details={
                                "endpoint": endpoint,
                                "status_code": status_code,
                                "request_size": len(long_input)
                            },
                            timestamp=datetime.now(),
                            cvss_score=7.0
                        )
                        results.append(result)
                    else:
                        results.append(SecurityTestResult(
                            test_id=f"input_validation_passed_{endpoint.replace('/', '_')}_{int(time.time())}",
                            test_type=SecurityTestType.INFO_DISCLOSURE,
                            severity=SecuritySeverity.LOW,
                            passed=True,
                            evidence=f"Input validation working properly for {endpoint}",
                            details={
                                "endpoint": endpoint,
                                "status_code": status_code
                            },
                            timestamp=datetime.now()
                        ))
            
            except Exception as e:
                logger.warning(f"Error testing input validation on {endpoint}: {e}")
        
        return results
    
    async def test_security_headers(self) -> List[SecurityTestResult]:
        """Test for security headers"""
        results = []
        
        try:
            async with self.session.get(f"{self.base_url}/health") as response:
                headers = dict(response.headers)
                
                # Check for important security headers
                missing_headers = []
                
                required_headers = [
                    'X-Content-Type-Options',
                    'X-Frame-Options', 
                    'X-XSS-Protection',
                    'Strict-Transport-Security',
                    'Content-Security-Policy'
                ]
                
                for header in required_headers:
                    if header not in headers:
                        missing_headers.append(header)
                
                if missing_headers:
                    result = SecurityTestResult(
                        test_id=f"missing_security_headers_{int(time.time())}",
                        test_type=SecurityTestType.INFO_DISCLOSURE,
                        severity=SecuritySeverity.MEDIUM,
                        passed=False,
                        evidence=f"Missing security headers: {missing_headers}",
                        details={
                            "missing_headers": missing_headers,
                            "present_headers": list(headers.keys()),
                            "all_headers": headers
                        },
                        timestamp=datetime.now(),
                        cvss_score=5.8
                    )
                    results.append(result)
                else:
                    results.append(SecurityTestResult(
                        test_id=f"security_headers_present_{int(time.time())}",
                        test_type=SecurityTestType.INFO_DISCLOSURE,
                        severity=SecuritySeverity.LOW,
                        passed=True,
                        evidence="All recommended security headers are present",
                        details={
                            "security_headers": [h for h in required_headers if h in headers]
                        },
                        timestamp=datetime.now()
                    ))
        
        except Exception as e:
            logger.error(f"Error testing security headers: {e}")
            results.append(SecurityTestResult(
                test_id=f"security_headers_error_{int(time.time())}",
                test_type=SecurityTestType.INFO_DISCLOSURE,
                severity=SecuritySeverity.HIGH,
                passed=False,
                evidence=f"Error testing security headers: {str(e)}",
                details={"error": str(e)},
                timestamp=datetime.now()
            ))
        
        return results
    
    def generate_security_report(self) -> Dict[str, Any]:
        """Generate a comprehensive security report"""
        if not self.test_results:
            return {"error": "No test results available"}
        
        # Calculate metrics
        total_tests = len(self.test_results)
        vulnerable_tests = len([r for r in self.test_results if not r.passed])
        critical_vulns = len([r for r in self.test_results if r.severity == SecuritySeverity.CRITICAL])
        high_vulns = len([r for r in self.test_results if r.severity == SecuritySeverity.HIGH])
        medium_vulns = len([r for r in self.test_results if r.severity == SecuritySeverity.MEDIUM])
        
        # Group by vulnerability type
        type_breakdown = {}
        for result in self.test_results:
            vtype = result.test_type.value
            if vtype not in type_breakdown:
                type_breakdown[vtype] = {"total": 0, "vulnerable": 0}
            type_breakdown[vtype]["total"] += 1
            if not result.passed:
                type_breakdown[vtype]["vulnerable"] += 1
        
        # Identify critical vulnerabilities
        critical_findings = [
            {
                "type": r.test_type.value,
                "severity": r.severity.value,
                "evidence": r.evidence,
                "cvss_score": r.cvss_score,
                "endpoint": r.details.get("endpoint", "unknown"),
                "timestamp": r.timestamp.isoformat()
            }
            for r in self.test_results
            if r.severity in [SecuritySeverity.CRITICAL, SecuritySeverity.HIGH] and not r.passed
        ]
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_tests": total_tests,
                "vulnerable_tests": vulnerable_tests,
                "secure_tests": total_tests - vulnerable_tests,
                "vulnerability_rate": vulnerable_tests / total_tests if total_tests > 0 else 0,
                "critical_vulnerabilities": critical_vulns,
                "high_vulnerabilities": high_vulns,
                "medium_vulnerabilities": medium_vulns
            },
            "breakdown_by_type": type_breakdown,
            "critical_findings": critical_findings,
            "security_score": 100 - (vulnerable_tests * 10),  # Simple scoring
            "recommendations": self._generate_security_recommendations()
        }
        
        return report
    
    def _generate_security_recommendations(self) -> List[str]:
        """Generate security recommendations based on test results"""
        recommendations = []
        
        if not self.test_results:
            return ["Run security tests to generate recommendations"]
        
        # Check for specific vulnerability types
        sql_vulns = [r for r in self.test_results if r.test_type == SecurityTestType.SQL_INJECTION and not r.passed]
        xss_vulns = [r for r in self.test_results if r.test_type == SecurityTestType.XSS and not r.passed]
        auth_vulns = [r for r in self.test_results if r.test_type == SecurityTestType.AUTH_BYPASS and not r.passed]
        missing_headers = [r for r in self.test_results if r.test_type == SecurityTestType.INFO_DISCLOSURE and "Missing security headers" in r.evidence]
        
        if sql_vulns:
            recommendations.append("Implement proper input sanitization and use parameterized queries to prevent SQL injection")
        
        if xss_vulns:
            recommendations.append("Implement proper output encoding and input validation to prevent XSS")
        
        if auth_vulns:
            recommendations.append("Strengthen authentication mechanisms and access controls")
        
        if missing_headers:
            recommendations.append("Implement security headers like X-Content-Type-Options, X-Frame-Options, etc.")
        
        if not recommendations:
            recommendations.append("No critical vulnerabilities detected. Maintain security testing practices.")
        
        return recommendations

# Global instance
security_tester = SecurityTester()

async def main():
    """Main function for testing security tester"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python security_tester.py <command> [options]")
        print("Commands:")
        print("  run-all-tests                     - Run all security tests")
        print("  test-sql-injection                - Test for SQL injection")
        print("  test-xss                          - Test for XSS vulnerabilities")
        print("  test-auth-bypass                  - Test for auth bypass")
        print("  test-csrf                         - Test for CSRF protection")
        print("  test-rate-limiting                - Test rate limiting")
        print("  test-input-validation             - Test input validation")
        print("  test-security-headers             - Test security headers")
        print("  report                            - Generate security report")
        print("  vulnerabilities [severity]        - Show vulnerabilities (critical, high, medium, low)")
        return
    
    command = sys.argv[1]
    
    async with SecurityTester() as tester:
        if command == "run-all-tests":
            results = await tester.run_comprehensive_security_tests()
            vulnerable = sum(1 for r in results if not r.passed)
            print(f"Security Test Results: {len(results) - vulnerable} secure, {vulnerable} vulnerable")
            
            severity_count = {}
            for result in results:
                severity = result.severity.value
                severity_count[severity] = severity_count.get(severity, 0) + (0 if result.passed else 1)
            
            for severity, count in severity_count.items():
                if count > 0:
                    print(f"  {severity.upper()}: {count} vulnerabilities")
        
        elif command == "test-sql-injection":
            results = await tester.test_sql_injection()
            vulnerable = sum(1 for r in results if not r.passed)
            print(f"SQL Injection Test: {len(results) - vulnerable} secure, {vulnerable} vulnerable")
        
        elif command == "test-xss":
            results = await tester.test_xss_vulnerabilities()
            vulnerable = sum(1 for r in results if not r.passed)
            print(f"XSS Test: {len(results) - vulnerable} secure, {vulnerable} vulnerable")
        
        elif command == "test-auth-bypass":
            results = await tester.test_auth_bypass()
            vulnerable = sum(1 for r in results if not r.passed)
            print(f"Auth Bypass Test: {len(results) - vulnerable} secure, {vulnerable} vulnerable")
        
        elif command == "test-csrf":
            results = await tester.test_csrf_protection()
            vulnerable = sum(1 for r in results if not r.passed)
            print(f"CSRF Test: {len(results) - vulnerable} secure, {vulnerable} vulnerable")
        
        elif command == "test-rate-limiting":
            results = await tester.test_rate_limiting()
            vulnerable = sum(1 for r in results if not r.passed)
            print(f"Rate Limiting Test: {len(results) - vulnerable} secure, {vulnerable} vulnerable")
        
        elif command == "test-input-validation":
            results = await tester.test_input_validation()
            vulnerable = sum(1 for r in results if not r.passed)
            print(f"Input Validation Test: {len(results) - vulnerable} secure, {vulnerable} vulnerable")
        
        elif command == "test-security-headers":
            results = await tester.test_security_headers()
            vulnerable = sum(1 for r in results if not r.passed)
            print(f"Security Headers Test: {len(results) - vulnerable} secure, {vulnerable} vulnerable")
        
        elif command == "report":
            report = tester.generate_security_report()
            print("Security Test Report:")
            print(json.dumps(report, indent=2))
        
        elif command == "vulnerabilities":
            severity_filter = sys.argv[2] if len(sys.argv) > 2 else None
            vulnerabilities = [r for r in tester.test_results if not r.passed]
            
            if severity_filter:
                vulnerabilities = [r for r in vulnerabilities if r.severity.value == severity_filter.lower()]
            
            print(f"Vulnerabilities found: {len(vulnerabilities)}")
            for v in vulnerabilities:
                print(f"  - {v.test_type.value}: {v.evidence}")
        
        else:
            print(f"Unknown command: {command}")

if __name__ == "__main__":
    asyncio.run(main())