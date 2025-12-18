#!/usr/bin/env python3
"""
🧪 CYBER CRACK PRO - Performance Tester
Performance and load testing for system optimization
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
import statistics
import psutil
import platform
from asyncio import Queue
import random

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class PerformanceTestType(Enum):
    LOAD_TEST = "load_test"
    STRESS_TEST = "stress_test"
    SOAK_TEST = "soak_test"
    SPIKE_TEST = "spike_test"
    BENCHMARK = "benchmark"

class PerformanceMetric(Enum):
    RESPONSE_TIME = "response_time"
    THROUGHPUT = "throughput"
    ERROR_RATE = "error_rate"
    CONCURRENT_USERS = "concurrent_users"
    MEMORY_USAGE = "memory_usage"
    CPU_USAGE = "cpu_usage"

@dataclass
class PerformanceResult:
    """Result of a performance test"""
    test_id: str
    test_type: PerformanceTestType
    metric: PerformanceMetric
    value: float
    threshold: float
    passed: bool
    details: Dict[str, Any]
    timestamp: datetime

class PerformanceTester:
    """Performance and load testing system"""
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.test_results: List[PerformanceResult] = []
        self.session = None
        self.results_queue = Queue()
        
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def run_load_test(self, 
                           num_clients: int = 10,
                           requests_per_client: int = 10,
                           endpoint: str = "/health",
                           duration: int = 60) -> List[PerformanceResult]:
        """Run a load test with specified number of concurrent clients"""
        logger.info(f"Starting load test: {num_clients} clients, {requests_per_client} requests each")
        
        start_time = time.time()
        all_results = []
        
        # Create tasks for concurrent clients
        tasks = []
        for i in range(num_clients):
            task = asyncio.create_task(self._simulate_client(endpoint, requests_per_client))
            tasks.append(task)
        
        # Wait for all clients to complete
        client_results = await asyncio.gather(*tasks)
        
        end_time = time.time()
        total_time = end_time - start_time
        
        # Aggregate results
        all_request_times = []
        all_statuses = []
        for client_result in client_results:
            all_request_times.extend(client_result['response_times'])
            all_statuses.extend(client_result['status_codes'])
        
        # Calculate metrics
        if all_request_times:
            avg_response_time = statistics.mean(all_request_times)
            median_response_time = statistics.median(all_request_times)
            p95_response_time = sorted(all_request_times)[int(0.95 * len(all_request_times))] if all_request_times else 0
            p99_response_time = sorted(all_request_times)[int(0.99 * len(all_request_times))] if all_request_times else 0
            max_response_time = max(all_request_times) if all_request_times else 0
            
            # Calculate throughput (requests per second)
            total_requests = len(all_request_times)
            throughput = total_requests / total_time if total_time > 0 else 0
            
            # Calculate error rate
            error_count = sum(1 for status in all_statuses if status >= 400)
            error_rate = error_count / len(all_statuses) if all_statuses else 0
            
            # Create result records
            results = [
                PerformanceResult(
                    test_id=f"load_avg_resp_{int(time.time())}",
                    test_type=PerformanceTestType.LOAD_TEST,
                    metric=PerformanceMetric.RESPONSE_TIME,
                    value=avg_response_time,
                    threshold=2.0,  # 2 second threshold
                    passed=avg_response_time < 2.0,
                    details={
                        "num_clients": num_clients,
                        "total_requests": total_requests,
                        "duration": total_time,
                        "throughput": throughput
                    },
                    timestamp=datetime.now()
                ),
                PerformanceResult(
                    test_id=f"load_throughput_{int(time.time())}",
                    test_type=PerformanceTestType.LOAD_TEST,
                    metric=PerformanceMetric.THROUGHPUT,
                    value=throughput,
                    threshold=10.0,  # 10 RPS threshold
                    passed=throughput >= 10.0,
                    details={
                        "num_clients": num_clients,
                        "total_requests": total_requests,
                        "duration": total_time,
                        "throughput": throughput
                    },
                    timestamp=datetime.now()
                ),
                PerformanceResult(
                    test_id=f"load_error_rate_{int(time.time())}",
                    test_type=PerformanceTestType.LOAD_TEST,
                    metric=PerformanceMetric.ERROR_RATE,
                    value=error_rate,
                    threshold=0.05,  # 5% error threshold
                    passed=error_rate < 0.05,
                    details={
                        "num_clients": num_clients,
                        "total_requests": total_requests,
                        "error_count": error_count,
                        "error_rate": error_rate
                    },
                    timestamp=datetime.now()
                )
            ]
            
            all_results.extend(results)
        
        # Add to test results
        self.test_results.extend(all_results)
        
        # Log summary
        logger.info(f"Load test completed: {total_requests} requests in {total_time:.2f}s")
        logger.info(f"  Avg Response Time: {avg_response_time:.3f}s")
        logger.info(f"  Throughput: {throughput:.2f} RPS")
        logger.info(f"  Error Rate: {error_rate:.2%}")
        
        return all_results
    
    async def _simulate_client(self, endpoint: str, num_requests: int) -> Dict[str, List]:
        """Simulate a client making multiple requests"""
        response_times = []
        status_codes = []
        
        for _ in range(num_requests):
            start_time = time.time()
            try:
                async with self.session.get(f"{self.base_url}{endpoint}") as response:
                    response_time = time.time() - start_time
                    response_times.append(response_time)
                    status_codes.append(response.status)
                    
                    # Add small delay to simulate realistic usage
                    await asyncio.sleep(random.uniform(0.01, 0.1))
                    
            except Exception as e:
                response_times.append(time.time() - start_time)  # Log as error with response time
                status_codes.append(599)  # Custom error code
                logger.warning(f"Request failed: {e}")
        
        return {
            'response_times': response_times,
            'status_codes': status_codes
        }
    
    async def run_stress_test(self, 
                             max_clients: int = 50,
                             ramp_up_period: int = 30,
                             steady_state_period: int = 60) -> List[PerformanceResult]:
        """Run a stress test by gradually increasing load"""
        logger.info(f"Starting stress test: up to {max_clients} clients")
        
        results = []
        all_response_times = []
        
        # Calculate ramp-up steps
        step_size = max(1, max_clients // 10)
        current_clients = 0
        
        start_time = time.time()
        
        while current_clients <= max_clients:
            # Add clients gradually
            step_clients = min(step_size, max_clients - current_clients)
            current_clients += step_clients
            
            logger.info(f"Ramping up to {current_clients} clients...")
            
            # Run test with current client count
            test_results = await self.run_load_test(
                num_clients=current_clients,
                requests_per_client=5,
                duration=ramp_up_period
            )
            
            # Extract response times from results
            for result in test_results:
                if result.metric == PerformanceMetric.RESPONSE_TIME:
                    all_response_times.append(result.value)
            
            results.extend(test_results)
            
            # Small delay between steps to allow system to stabilize
            await asyncio.sleep(2)
        
        # Calculate stress test metrics
        if all_response_times:
            max_response_time = max(all_response_times)
            
            stress_result = PerformanceResult(
                test_id=f"stress_max_resp_{int(time.time())}",
                test_type=PerformanceTestType.STRESS_TEST,
                metric=PerformanceMetric.RESPONSE_TIME,
                value=max_response_time,
                threshold=5.0,  # 5 second threshold under stress
                passed=max_response_time < 5.0,
                details={
                    "max_clients": max_clients,
                    "ramp_up_period": ramp_up_period,
                    "steady_state_period": steady_state_period,
                    "max_response_time": max_response_time
                },
                timestamp=datetime.now()
            )
            results.append(stress_result)
            self.test_results.append(stress_result)
        
        logger.info(f"Stress test completed with max {max_response_time:.3f}s response time")
        return results
    
    async def run_benchmark(self, endpoint: str = "/health", iterations: int = 100) -> List[PerformanceResult]:
        """Run a benchmark test for single request performance"""
        logger.info(f"Starting benchmark test: {iterations} iterations")
        
        response_times = []
        start_time = time.time()
        
        for i in range(iterations):
            req_start = time.time()
            try:
                async with self.session.get(f"{self.base_url}{endpoint}") as response:
                    await response.text()  # Consume response
                    response_time = time.time() - req_start
                    response_times.append(response_time)
            except Exception as e:
                logger.warning(f"Benchmark request {i} failed: {e}")
                response_times.append(float('inf'))  # Mark as failed
        
        end_time = time.time()
        total_time = end_time - start_time
        
        if response_times and all(rt != float('inf') for rt in response_times):
            avg_time = statistics.mean(rt for rt in response_times if rt != float('inf'))
            median_time = statistics.median(rt for rt in response_times if rt != float('inf'))
            min_time = min(rt for rt in response_times if rt != float('inf'))
            
            benchmark_results = [
                PerformanceResult(
                    test_id=f"benchmark_avg_{int(time.time())}",
                    test_type=PerformanceTestType.BENCHMARK,
                    metric=PerformanceMetric.RESPONSE_TIME,
                    value=avg_time,
                    threshold=1.0,  # 1 second threshold
                    passed=avg_time < 1.0,
                    details={
                        "iterations": iterations,
                        "total_time": total_time,
                        "average_response_time": avg_time,
                        "median_response_time": median_time,
                        "min_response_time": min_time
                    },
                    timestamp=datetime.now()
                )
            ]
            
            self.test_results.extend(benchmark_results)
            logger.info(f"Benchmark completed: avg={avg_time:.3f}s, median={median_time:.3f}s")
            return benchmark_results
        else:
            logger.error("All benchmark requests failed")
            return []
    
    async def monitor_system_resources(self, duration: int = 60) -> List[PerformanceResult]:
        """Monitor system resources during testing"""
        logger.info(f"Monitoring system resources for {duration} seconds")
        
        cpu_readings = []
        memory_readings = []
        start_time = time.time()
        
        while time.time() - start_time < duration:
            # Get CPU and memory usage
            cpu_percent = psutil.cpu_percent(interval=1)
            memory_percent = psutil.virtual_memory().percent
            
            cpu_readings.append(cpu_percent)
            memory_readings.append(memory_percent)
            
            await asyncio.sleep(1)
        
        # Calculate resource metrics
        results = []
        
        if cpu_readings:
            avg_cpu = statistics.mean(cpu_readings)
            max_cpu = max(cpu_readings)
            
            results.append(PerformanceResult(
                test_id=f"cpu_usage_{int(time.time())}",
                test_type=PerformanceTestType.LOAD_TEST,
                metric=PerformanceMetric.CPU_USAGE,
                value=avg_cpu,
                threshold=80.0,  # 80% CPU threshold
                passed=avg_cpu < 80.0,
                details={
                    "duration": duration,
                    "average_cpu": avg_cpu,
                    "max_cpu": max_cpu,
                    "readings": cpu_readings
                },
                timestamp=datetime.now()
            ))
        
        if memory_readings:
            avg_memory = statistics.mean(memory_readings)
            max_memory = max(memory_readings)
            
            results.append(PerformanceResult(
                test_id=f"memory_usage_{int(time.time())}",
                test_type=PerformanceTestType.LOAD_TEST,
                metric=PerformanceMetric.MEMORY_USAGE,
                value=avg_memory,
                threshold=80.0,  # 80% memory threshold
                passed=avg_memory < 80.0,
                details={
                    "duration": duration,
                    "average_memory": avg_memory,
                    "max_memory": max_memory,
                    "readings": memory_readings
                },
                timestamp=datetime.now()
            ))
        
        self.test_results.extend(results)
        return results
    
    def generate_performance_report(self) -> Dict[str, Any]:
        """Generate a comprehensive performance report"""
        if not self.test_results:
            return {"error": "No test results available"}
        
        # Calculate overall metrics
        response_times = [r.value for r in self.test_results if r.metric == PerformanceMetric.RESPONSE_TIME]
        throughputs = [r.value for r in self.test_results if r.metric == PerformanceMetric.THROUGHPUT]
        error_rates = [r.value for r in self.test_results if r.metric == PerformanceMetric.ERROR_RATE]
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_tests": len(self.test_results),
                "passed_tests": len([r for r in self.test_results if r.passed]),
                "failed_tests": len([r for r in self.test_results if not r.passed]),
                "success_rate": len([r for r in self.test_results if r.passed]) / len(self.test_results)
            },
            "performance_metrics": {
                "response_time": {
                    "avg": statistics.mean(response_times) if response_times else 0,
                    "min": min(response_times) if response_times else 0,
                    "max": max(response_times) if response_times else 0,
                    "median": statistics.median(response_times) if response_times else 0
                } if response_times else {},
                "throughput": {
                    "avg": statistics.mean(throughputs) if throughputs else 0,
                    "min": min(throughputs) if throughputs else 0,
                    "max": max(throughputs) if throughputs else 0
                } if throughputs else {},
                "error_rate": {
                    "avg": statistics.mean(error_rates) if error_rates else 0,
                    "max": max(error_rates) if error_rates else 0
                } if error_rates else {}
            },
            "test_breakdown": {
                test_type.value: len([r for r in self.test_results if r.test_type == test_type])
                for test_type in PerformanceTestType
            },
            "system_info": {
                "platform": platform.platform(),
                "cpu_count": os.cpu_count(),
                "memory_total_gb": psutil.virtual_memory().total / (1024**3)
            },
            "recommendations": self._generate_recommendations()
        }
        
        return report
    
    def _generate_recommendations(self) -> List[str]:
        """Generate performance recommendations based on test results"""
        recommendations = []
        
        if not self.test_results:
            return ["Run performance tests to generate recommendations"]
        
        # Check for performance issues
        slow_response_tests = [r for r in self.test_results 
                              if r.metric == PerformanceMetric.RESPONSE_TIME and r.value > r.threshold]
        
        if slow_response_tests:
            avg_slow_time = statistics.mean(r.value for r in slow_response_tests)
            recommendations.append(f"Response times are too high (avg: {avg_slow_time:.3f}s). Consider optimizing backend performance or scaling infrastructure.")
        
        high_error_rate_tests = [r for r in self.test_results 
                                if r.metric == PerformanceMetric.ERROR_RATE and r.value > r.threshold]
        
        if high_error_rate_tests:
            avg_error_rate = statistics.mean(r.value for r in high_error_rate_tests)
            recommendations.append(f"High error rate detected ({avg_error_rate:.2%}). Check system stability and error handling.")
        
        high_resource_usage_tests = [r for r in self.test_results 
                                   if r.metric in [PerformanceMetric.CPU_USAGE, PerformanceMetric.MEMORY_USAGE] 
                                   and r.value > r.threshold]
        
        if high_resource_usage_tests:
            recommendations.append("High resource usage detected. Consider optimizing resource consumption or scaling infrastructure.")
        
        if not recommendations:
            recommendations.append("Performance metrics are within acceptable ranges. Continue monitoring.")
        
        return recommendations
    
    async def run_soak_test(self, duration: int = 3600, concurrent_users: int = 5) -> List[PerformanceResult]:
        """Run a soak test for extended period"""
        logger.info(f"Starting soak test: {duration}s with {concurrent_users} users")
        
        start_time = time.time()
        end_time = start_time + duration
        results = []
        
        # Create tasks for concurrent users
        tasks = []
        for i in range(concurrent_users):
            task = asyncio.create_task(self._run_soak_user(end_time))
            tasks.append(task)
        
        # Wait for all tasks to complete
        user_results = await asyncio.gather(*tasks)
        
        # Aggregate results
        all_response_times = []
        for user_result in user_results:
            all_response_times.extend(user_result)
        
        if all_response_times:
            avg_response_time = statistics.mean(all_response_times)
            
            soak_result = PerformanceResult(
                test_id=f"soak_test_{int(time.time())}",
                test_type=PerformanceTestType.SOAK_TEST,
                metric=PerformanceMetric.RESPONSE_TIME,
                value=avg_response_time,
                threshold=2.0,
                passed=avg_response_time < 2.0,
                details={
                    "duration": duration,
                    "concurrent_users": concurrent_users,
                    "total_requests": len(all_response_times),
                    "average_response_time": avg_response_time
                },
                timestamp=datetime.now()
            )
            
            results.append(soak_result)
            self.test_results.append(soak_result)
        
        logger.info(f"Soak test completed: {len(all_response_times)} requests")
        return results
    
    async def _run_soak_user(self, end_time: float) -> List[float]:
        """Run a single user for soak test duration"""
        response_times = []
        
        while time.time() < end_time:
            start_time = time.time()
            try:
                async with self.session.get(f"{self.base_url}/health") as response:
                    await response.text()  # Consume response
                    response_time = time.time() - start_time
                    response_times.append(response_time)
            except Exception:
                pass  # Continue on error
            
            # Random delay between requests
            await asyncio.sleep(random.uniform(1, 5))
        
        return response_times

# Global instance
performance_tester = PerformanceTester()

async def main():
    """Main function for testing performance tester"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python performance_tester.py <command> [options]")
        print("Commands:")
        print("  load-test [clients] [requests] [duration] - Run load test")
        print("  stress-test [max_clients] [ramp_up] [steady] - Run stress test")
        print("  benchmark [iterations] - Run benchmark test")
        print("  soak-test [duration] [users] - Run soak test")
        print("  resource-monitor [duration] - Monitor system resources")
        print("  report - Generate performance report")
        print("  metrics - Show current performance metrics")
        return
    
    command = sys.argv[1]
    
    async with PerformanceTester() as tester:
        if command == "load-test":
            clients = int(sys.argv[2]) if len(sys.argv) > 2 else 10
            requests = int(sys.argv[3]) if len(sys.argv) > 3 else 10
            duration = int(sys.argv[4]) if len(sys.argv) > 4 else 60
            
            results = await tester.run_load_test(clients, requests, "/health", duration)
            passed = sum(1 for r in results if r.passed)
            print(f"Load Test: {passed}/{len(results)} metrics passed")
        
        elif command == "stress-test":
            max_clients = int(sys.argv[2]) if len(sys.argv) > 2 else 50
            ramp_up = int(sys.argv[3]) if len(sys.argv) > 3 else 30
            steady = int(sys.argv[4]) if len(sys.argv) > 4 else 60
            
            results = await tester.run_stress_test(max_clients, ramp_up, steady)
            print(f"Stress Test completed with {len(results)} measurements")
        
        elif command == "benchmark":
            iterations = int(sys.argv[2]) if len(sys.argv) > 2 else 100
            
            results = await tester.run_benchmark("/health", iterations)
            if results:
                avg_time = results[0].value if results[0].value != float('inf') else 0
                print(f"Benchmark: Average response time {avg_time:.3f}s")
        
        elif command == "soak-test":
            duration = int(sys.argv[2]) if len(sys.argv) > 2 else 3600  # 1 hour
            users = int(sys.argv[3]) if len(sys.argv) > 3 else 5
            
            results = await tester.run_soak_test(duration, users)
            print(f"Soak Test: {len(results)} results")
        
        elif command == "resource-monitor":
            duration = int(sys.argv[2]) if len(sys.argv) > 2 else 60
            
            results = await tester.monitor_system_resources(duration)
            print(f"Resource Monitor: {len(results)} metrics collected")
        
        elif command == "report":
            report = tester.generate_performance_report()
            print("Performance Test Report:")
            print(json.dumps(report, indent=2))
        
        elif command == "metrics":
            print("Current Performance Results:")
            for result in tester.test_results[-10:]:  # Last 10 results
                status = "✓" if result.passed else "✗"
                print(f"  {status} {result.test_type.value} - {result.metric.value}: {result.value:.3f} (threshold: {result.threshold})")
        
        else:
            print(f"Unknown command: {command}")

if __name__ == "__main__":
    asyncio.run(main())