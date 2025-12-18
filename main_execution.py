#!/usr/bin/env python3
"""
🚀 CYBER CRACK PRO - MAIN EXECUTION SCRIPT
Menggabungkan semua sistem utama dalam satu titik eksekusi
"""

import os
import sys
import asyncio
import argparse
from typing import Dict, Any, Optional

# Setup path untuk import modul
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import semua modul utama
from injection_orchestrator import get_injection_orchestrator
from telegram_crack_bot import get_telegram_crack_bot
from success_rate_optimizer import get_success_rate_optimizer
from quality_assurance import get_quality_assurance
from apk_analyzer import get_apk_analyzer
from insane_crack_orchestrator import get_insane_crack_orchestrator
from insane_analyzer import get_insane_analyzer
from insane_execution_engine import get_insane_execution_engine

# Import untuk integrasi AI
from ai_config import get_ai_config


class CyberCrackPro:
    """
    Sistem utama Cyber Crack Pro - menggabungkan semua komponen
    """
    
    def __init__(self):
        self.orchestrator = get_injection_orchestrator()
        self.analyzer = get_apk_analyzer()
        self.insane_analyzer = get_insane_analyzer()
        self.insane_executor = get_insane_execution_engine()
        self.insane_orchestrator = get_insane_crack_orchestrator()
        self.optimizer = get_success_rate_optimizer()
        self.quality = get_quality_assurance()
        self.ai_config = get_ai_config()
        
        # Direktori kerja
        self.work_dir = "cyber_crack_work"
        self.results_dir = "cyber_crack_results"
        os.makedirs(self.work_dir, exist_ok=True)
        os.makedirs(self.results_dir, exist_ok=True)
    
    def run_analysis(self, apk_path: str, insane_mode: bool = False):
        """Jalankan analisis pada APK"""
        print(f"🔍 Starting {'INSANE' if insane_mode else 'standard'} analysis for: {apk_path}")
        
        if insane_mode:
            analysis = self.insane_analyzer.perform_insane_analysis(apk_path)
        else:
            analysis = self.analyzer.perform_comprehensive_analysis(apk_path)
        
        print(f"📊 Analysis completed in {analysis['analysis_time']:.2f}s")
        return analysis
    
    def run_crack(self, apk_path: str, mode: str = "standard"):
        """Jalankan proses crack pada APK"""
        print(f"🎯 Starting crack in {mode} mode for: {apk_path}")
        
        if mode == "insane":
            result, success = self.orchestrator.execute_injection(apk_path, execution_mode="insane")
        elif mode == "advanced":
            result, success = self.orchestrator.execute_injection(apk_path, execution_mode="advanced")
        else:
            result, success = self.orchestrator.execute_injection(apk_path, execution_mode="standard")
        
        return result, success
    
    def run_telegram_bot(self, bot_token: str):
        """Jalankan bot Telegram"""
        print("🤖 Starting Telegram Crack Bot...")
        bot = get_telegram_crack_bot(bot_token)
        try:
            asyncio.run(bot.run())
        except KeyboardInterrupt:
            print("\n🛑 Telegram bot stopped by user")
        except Exception as e:
            print(f"❌ Error running bot: {str(e)}")
    
    def run_batch_crack(self, apk_list: list, mode: str = "standard"):
        """Jalankan crack batch untuk banyak APK"""
        print(f"🔄 Starting batch processing for {len(apk_list)} APKs in {mode} mode")
        
        batch_results = {
            "total": len(apk_list),
            "successful": 0,
            "failed": 0,
            "results": []
        }
        
        for i, apk_path in enumerate(apk_list):
            print(f"📦 Processing {i+1}/{len(apk_list)}: {os.path.basename(apk_path)}")
            
            result, success = self.run_crack(apk_path, mode)
            
            batch_results["results"].append(result)
            if success:
                batch_results["successful"] += 1
            else:
                batch_results["failed"] += 1
        
        print(f"✅ Batch completed: {batch_results['successful']} successful, {batch_results['failed']} failed")
        return batch_results


def main():
    parser = argparse.ArgumentParser(description='Cyber Crack Pro - Advanced APK Cracking System')
    parser.add_argument('command', help='Command to execute: crack, analyze, bot, batch')
    parser.add_argument('target', nargs='?', help='APK file path or bot token')
    parser.add_argument('--mode', choices=['standard', 'advanced', 'insane'], default='standard',
                       help='Processing mode (default: standard)')
    parser.add_argument('--batch', nargs='+', help='Multiple APK files for batch processing')
    parser.add_argument('--insane', action='store_true', help='Use insane analysis mode')
    parser.add_argument('--config', help='Configuration file path')
    
    args = parser.parse_args()
    
    ccp = CyberCrackPro()
    
    if args.command == "crack":
        if not args.target:
            print("❌ Error: Please specify APK file path")
            return
        
        result, success = ccp.run_crack(args.target, args.mode)
        
        if success:
            print(f"🎯 Success! Result: {result['result_apk']}")
            print(f"⏱️ Time: {result['processing_time']:.2f}s")
            
            if args.mode == "insane":
                insane_details = result.get('insane_details', {})
                if insane_details:
                    print(f"🎪 Insane mode details:")
                    print(f"   - Techniques: {insane_details.get('techniques_used', 'N/A')}")
                    print(f"   - Threat handled: {insane_details.get('threat_level_handled', 'N/A')}")
                    print(f"   - Confidence: {result.get('bypass_confidence', 0):.2%}")
        else:
            print(f"❌ Failed: {result.get('error', 'Unknown error')}")
    
    elif args.command == "analyze":
        if not args.target:
            print("❌ Error: Please specify APK file path")
            return
        
        analysis = ccp.run_analysis(args.target, args.insane)
        print(f"🔍 Analysis completed for: {os.path.basename(args.target)}")
        print(f"📊 Threat level: {analysis.get('overall_threat_level', 'N/A')}")
        print(f"🎯 Estimated success: {analysis.get('estimated_success_rate', 0):.2%}")
        
    elif args.command == "bot":
        if not args.target:
            print("❌ Error: Please specify bot token")
            return
        
        ccp.run_telegram_bot(args.target)
    
    elif args.command == "batch":
        if args.batch:
            apk_list = args.batch
        elif args.target:
            # Jika hanya satu target dan --batch tidak digunakan, buat list dari satu file
            apk_list = [args.target]
        else:
            print("❌ Error: Please specify APK files for batch processing")
            return
        
        results = ccp.run_batch_crack(apk_list, args.mode)
        print(f"📊 Batch results: {results['successful']}/{results['total']} successful")
    
    else:
        print(f"❌ Unknown command: {args.command}")
        print("Available commands: crack, analyze, bot, batch")


if __name__ == "__main__":
    main()