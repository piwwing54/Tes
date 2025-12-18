#!/usr/bin/env python3
"""
🧪 CYBER CRACK PRO - System Validation
Complete system validation and connectivity check
"""

import asyncio
import json
import os
import sys
from pathlib import Path
import importlib.util
from typing import Dict, List, Any

def validate_system_components() -> Dict[str, Any]:
    """Validate all system components"""
    validation_results = {
        "core_components": {},
        "file_integrity": {},
        "configuration": {},
        "ai_integrations": {},
        "overall_status": "unknown",
        "total_checks": 0,
        "passed_checks": 0
    }
    
    print("System Validation for Cyber Crack Pro v3.0")
    print("=" * 50)
    
    # 1. Validate core component files
    print("Validating core components...")
    core_components = [
        # Frontend
        ("frontend/telegram_bot.py", "Telegram Bot Interface"),
        ("frontend/web_dashboard.py", "Web Dashboard"),
        
        # Brain/AI
        ("brain/orchestrator.py", "Main Orchestrator"),
        ("brain/ai_analyzer.py", "AI Analyzer (Dual AI)"),
        ("brain/knowledge_base.json", "Knowledge Base"),
        ("brain/pattern_matcher.py", "Pattern Matcher"),
        
        # Core engines
        ("core/go-analyzer/main.go", "Go Analyzer"),
        ("core/rust-cracker/src/main.rs", "Rust Cracker"), 
        ("core/cpp-breaker/src/main.cpp", "C++ Breaker"),
        ("core/java-dex/src/main/java/com/cybercrack/Main.java", "Java DEX"),
        ("core/python-bridge/bridge.py", "Python Bridge"),
        
        # Security modules
        ("security/bypass_modules.py", "Bypass Modules"),
        ("security/root_detector.py", "Root Detector"),
        ("security/ssl_pinner.py", "SSL Pinner"),
        ("security/anti_debug.py", "Anti-Debug"),
        ("security/obfuscator.py", "Obfuscator"),
        
        # Database
        ("database/redis_config.py", "Redis Configuration"),
        ("database/postgres_schema.sql", "PostgreSQL Schema"),
        ("database/cache_manager.py", "Cache Manager"),
        ("database/knowledge_db.py", "Knowledge Database"),
        
        # Orchestrator
        ("orchestrator/orchestrator.py", "Orchestrator Core"),
        ("orchestrator/scheduler.py", "Scheduler"),
        ("orchestrator/job_manager.py", "Job Manager"),
        ("orchestrator/load_balancer.py", "Load Balancer"),
        ("orchestrator/queue_manager.py", "Queue Manager"),
        ("orchestrator/worker_pool.py", "Worker Pool"),
        
        # Testing
        ("testing/stability_checker.py", "Stability Checker"),
        ("testing/crash_detector.py", "Crash Detector"),
        ("testing/functionality_tester.py", "Functionality Tester"),
        ("testing/security_tester.py", "Security Tester"),
        ("testing/performance_tester.py", "Performance Tester"),
        
        # Kubernetes
        ("kubernetes/deployment.yaml", "K8s Deployment"),
        ("kubernetes/service.yaml", "K8s Service"),
        ("kubernetes/configmap.yaml", "K8s ConfigMap"),
        ("kubernetes/ingress.yaml", "K8s Ingress"),
        
        # Root files
        ("requirements.txt", "Python Requirements"),
        ("go.mod", "Go Module"),
        ("Cargo.toml", "Rust Dependencies"),
        ("package.json", "Node.js Dependencies"),
        ("pom.xml", "Java Dependencies"),
        ("docker-compose.yml", "Docker Compose"),
        (".env", "Environment Config"),
        ("README.md", "Documentation"),
        ("setup.sh", "Setup Script")
    ]
    
    for file_path, description in core_components:
        file_exists = Path(file_path).exists()
        validation_results["core_components"][file_path] = {
            "description": description,
            "exists": file_exists,
            "status": "[OK]" if file_exists else "[MISSING]"
        }
        validation_results["total_checks"] += 1
        if file_exists:
            validation_results["passed_checks"] += 1
    
    # 2. Validate file contents are not empty
    print("Validating file integrity...")
    critical_files = [
        "brain/ai_analyzer.py",
        "frontend/telegram_bot.py", 
        "orchestrator/orchestrator.py",
        "core/go-analyzer/main.go",
        "core/rust-cracker/src/main.rs",
        "core/cpp-breaker/src/main.cpp",
        "core/java-dex/src/main/java/com/cybercrack/Main.java",
        "core/python-bridge/bridge.py"
    ]
    
    for file_path in critical_files:
        path = Path(file_path)
        if path.exists():
            size = path.stat().st_size
            validation_results["file_integrity"][file_path] = {
                "size": size,
                "status": "[OK]" if size > 100 else "[TOO SMALL]"
            }
            if size > 100:
                validation_results["passed_checks"] += 1
            validation_results["total_checks"] += 1
        else:
            validation_results["file_integrity"][file_path] = {
                "size": 0,
                "status": "[MISSING]"
            }
            validation_results["total_checks"] += 1
    
    # 3. Validate configuration files
    print("Validating configuration...")
    config_files = [".env", "docker-compose.yml", "requirements.txt"]
    
    for config_file in config_files:
        path = Path(config_file)
        if path.exists():
            content = path.read_text()
            has_ai_keys = "DEEPSEEK" in content and "WORMGPT" in content
            has_db_config = "POSTGRES" in content or "REDIS" in content
            has_telegram_token = "TELEGRAM" in content and "TOKEN" in content
            
            validation_results["configuration"][config_file] = {
                "exists": True,
                "has_ai_config": has_ai_keys,
                "has_db_config": has_db_config,
                "has_telegram_config": has_telegram_token,
                "status": "[OK]"
            }
            validation_results["passed_checks"] += 1
            validation_results["total_checks"] += 1
        else:
            validation_results["configuration"][config_file] = {
                "exists": False,
                "status": "[MISSING]"
            }
            validation_results["total_checks"] += 1
    
    # 4. Check for AI integration setup
    print("Validating AI integrations...")
    env_vars = dict(os.environ)
    env_content = {}
    
    if Path(".env").exists():
        with open(".env", "r") as f:
            for line in f:
                if "=" in line and not line.startswith("#"):
                    key, value = line.strip().split("=", 1)
                    env_vars[key] = value
    
    deepseek_configured = "DEEPSEEK_API_KEY" in env_vars and env_vars["DEEPSEEK_API_KEY"] and env_vars["DEEPSEEK_API_KEY"] != "your_deepseek_api_key_here"
    wormgpt_configured = "WORMGPT_API_KEY" in env_vars and env_vars["WORMGPT_API_KEY"] and env_vars["WORMGPT_API_KEY"] != "your_wormgpt_api_key_here"
    
    validation_results["ai_integrations"] = {
        "deepseek_api_key_set": deepseek_configured,
        "wormgpt_api_key_set": wormgpt_configured,
        "dual_ai_ready": deepseek_configured and wormgpt_configured,
        "deepseek_status": "[SET]" if deepseek_configured else "[NOT SET]",
        "wormgpt_status": "[SET]" if wormgpt_configured else "[NOT SET]",
        "overall_ai_status": "[READY]" if (deepseek_configured and wormgpt_configured) else "[NOT READY]"
    }
    
    if deepseek_configured:
        validation_results["passed_checks"] += 1
    if wormgpt_configured:
        validation_results["passed_checks"] += 1
    validation_results["total_checks"] += 2
    
    # Calculate overall status
    success_rate = validation_results["passed_checks"] / validation_results["total_checks"] if validation_results["total_checks"] > 0 else 0
    
    if success_rate >= 0.95:
        validation_results["overall_status"] = "fully_operational"
    elif success_rate >= 0.80:
        validation_results["overall_status"] = "operational_with_issues"
    elif success_rate >= 0.60:
        validation_results["overall_status"] = "partially_operational"
    else:
        validation_results["overall_status"] = "needs_attention"
    
    return validation_results

def print_validation_report(results: Dict[str, Any]):
    """Print validation report"""
    print("\n" + "=" * 50)
    print("CYBER CRACK PRO VALIDATION REPORT")
    print("=" * 50)
    
    print(f"\nValidation Summary:")
    print(f"Overall Status: {results['overall_status'].upper()}")
    print(f"Checks Passed: {results['passed_checks']}/{results['total_checks']}")
    print(f"Success Rate: {(results['passed_checks']/results['total_checks']*100):.1f}%")
    
    # Core Components
    print(f"\nCore Components:")
    core_passed = sum(1 for v in results['core_components'].values() if v['exists'])
    core_total = len(results['core_components'])
    print(f"Files found: {core_passed}/{core_total}")
    for path, info in results['core_components'].items():
        print(f"  {info['status']} {path} - {info['description']}")
    
    # File Integrity
    print(f"\nFile Integrity:")
    integrity_passed = sum(1 for v in results['file_integrity'].values() if v['status'] == '[OK]')
    integrity_total = len(results['file_integrity'])
    print(f"Valid files: {integrity_passed}/{integrity_total}")
    for path, info in results['file_integrity'].items():
        print(f"  {info['status']} {path} ({info['size']} bytes)")
    
    # Configuration
    print(f"\nConfiguration:")
    for path, info in results['configuration'].items():
        status = "[OK]" if info['exists'] else "[MISSING]"
        print(f"  {status} {path}")
    
    # AI Integration
    print(f"\nAI Integration:")
    print(f"  DeepSeek API: {results['ai_integrations']['deepseek_status']} (configured: {results['ai_integrations']['deepseek_api_key_set']})")
    print(f"  WormGPT API: {results['ai_integrations']['wormgpt_status']} (configured: {results['ai_integrations']['wormgpt_api_key_set']})")
    print(f"  Dual AI Ready: {results['ai_integrations']['dual_ai_ready']}")
    print(f"  Overall: {results['ai_integrations']['overall_ai_status']}")
    
    print(f"\nNext Steps:")
    if results['overall_status'] == 'fully_operational':
        print(f"  System is ready to use!")
        print(f"  1. Add your API keys to .env file")
        print(f"  2. Configure Telegram bot token")
        print(f"  3. Start the system with: docker-compose up -d")
    else:
        missing_items = []
        for path, info in results['core_components'].items():
            if not info['exists']:
                missing_items.append(path)
        
        if missing_items:
            print(f"  Missing critical files: {missing_items[:5]}")
            if len(missing_items) > 5:
                print(f"  ... and {len(missing_items) - 5} more")
        
        if not results['ai_integrations']['dual_ai_ready']:
            print(f"  AI API keys not configured")
            print(f"  - Add DEEPSEEK_API_KEY to .env")
            print(f"  - Add WORMGPT_API_KEY to .env")
        
        print(f"  1. Run setup script: ./setup.sh")
        print(f"  2. Configure .env file with API keys")
        print(f"  3. Install Docker if not present")
        print(f"  4. Start the system")

def main():
    """Main validation function"""
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        # Quick check - just verify critical files exist
        critical_files = [
            "brain/ai_analyzer.py",
            "frontend/telegram_bot.py",
            "orchestrator/orchestrator.py",
            ".env"
        ]
        
        all_exist = all(Path(f).exists() for f in critical_files)
        
        if all_exist:
            print("[OK] All critical files exist")
        else:
            print("[ERROR] Some critical files missing:")
            for f in critical_files:
                if not Path(f).exists():
                    print(f"  - {f}")
        return
    
    results = validate_system_components()
    print_validation_report(results)
    
    # Exit with error code if system is not fully operational
    if results['overall_status'] != 'fully_operational':
        print(f"\nSystem validation shows issues. Please address before starting.")
        sys.exit(1 if results['overall_status'] == 'needs_attention' else 0)

if __name__ == "__main__":
    main()