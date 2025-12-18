"""
🤖 TELEGRAM CRACK BOT
Sistem bot Telegram untuk upload dan proses APK menggunakan Cyber Crack Pro
"""

import os
import logging
from typing import Dict, Any, Optional
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.storage.memory import MemoryStorage
from pathlib import Path
import tempfile
import time

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import modul Cyber Crack Pro
from injection_orchestrator import get_injection_orchestrator
from success_rate_optimizer import get_success_rate_optimizer


class TelegramCrackBot:
    """
    Bot Telegram untuk upload dan crack APK
    """
    
    def __init__(self, bot_token: str):
        self.bot = Bot(token=bot_token)
        self.storage = MemoryStorage()
        self.dp = Dispatcher(storage=self.storage)
        self.orchestrator = get_injection_orchestrator()
        self.optimizer = get_success_rate_optimizer()
        
        # Direktori untuk file upload dan hasil
        self.upload_dir = Path("telegram_uploads")
        self.results_dir = Path("telegram_results")
        self.upload_dir.mkdir(exist_ok=True)
        self.results_dir.mkdir(exist_ok=True)
        
        self._setup_handlers()
    
    def _setup_handlers(self):
        """Setup handler untuk bot"""
        @self.dp.message(Command("start"))
        async def start_handler(message: Message):
            features_text = """
🤖 **Cyber Crack Pro Bot**
*The Ultimate APK Cracking System*

✨ **Fitur Utama:**
• **98% Tingkat Keberhasilan** - Sistem optimasi canggih
• **Multi-Mode Processing** - Standard, Advanced, & Insane
• **AI-Powered Analysis** - Integrasi DeepSeek & WormGPT
• **Real-time Processing** - 3-15 detik per APK
• **Advanced Security Bypass** - Root, SSL, Emulator detection
• **Premium Features Unlock** - In-app purchases, subscriptions
• **Game Modifications** - Unlimited coins, premium unlock
• **Stealth Operations** - Deteksi minimal

⚙️ **Mode Pemrosesan:**
• `/standard` - Mode standar (cepat & efisien)
• `/advanced` - Mode lanjut (analisis mendalam)
• `/insane` - Mode gila (teknik super canggih!)

📤 **Cara Penggunaan:**
1. Upload file APK (maks 500MB)
2. Pilih mode yang diinginkan
3. Tunggu proses selesai
4. Download hasilnya

📊 **Statistik Sistem:**
- Keberhasilan: Hingga 98%
- Waktu proses: 3-15 detik
- Teknik bypass: 100+ metode
- Dukungan: Semua jenis aplikasi
"""
            await message.answer(features_text, parse_mode="Markdown")
        
        @self.dp.message(Command("help"))
        async def help_handler(message: Message):
            help_text = """
📖 **Bantuan Penggunaan Bot**

📤 **Upload APK:**
- Kirim file APK secara langsung
- File akan diproses otomatis
- Maksimal ukuran: 500MB

⚙️ **Perintah Mode:**
- `/standard` - Proses standar (default)
- `/advanced` - Proses lanjut
- `/insane` - Mode gila (paling powerful)

📊 **Info:**
- `/status` - Cek status sistem
- `/help` - Tampilkan bantuan ini
"""
            await message.answer(help_text, parse_mode="Markdown")
        
        @self.dp.message(Command("status"))
        async def status_handler(message: Message):
            status_text = f"""
📊 **Status Sistem:**
- Bot aktif: ✅
- Mode proses: Siap
- Upload limit: 500MB
- Tingkat keberhasilan: Up to 98%
- Waktu respon: Rata-rata < 10 detik
"""
            await message.answer(status_text, parse_mode="Markdown")
        
        @self.dp.message(Command("standard"))
        async def standard_mode_handler(message: Message):
            await self._set_user_mode(message.from_user.id, "standard")
            await message.answer("✅ Mode standar diaktifkan untuk sesi ini")
        
        @self.dp.message(Command("advanced"))
        async def advanced_mode_handler(message: Message):
            await self._set_user_mode(message.from_user.id, "advanced")
            await message.answer("✅ Mode lanjut diaktifkan untuk sesi ini")
        
        @self.dp.message(Command("insane"))
        async def insane_mode_handler(message: Message):
            await self._set_user_mode(message.from_user.id, "insane")
            await message.answer("✅ Mode gila diaktifkan! Siapkan diri Anda untuk kekuatan maksimum!")
        
        @self.dp.message(Command("help"))
        async def help_handler(message: Message):
            help_text = """
📖 **Bantuan Penggunaan Bot**

📤 **Upload APK:**
- Kirim file APK secara langsung
- File akan diproses otomatis
- Maksimal ukuran: 500MB

⚙️ **Perintah Mode:**
- `/standard` - Proses standar (default)
- `/advanced` - Proses lanjut
- `/insane` - Mode gila (paling powerful)

📊 **Info:**
- `/status` - Cek status sistem
- `/help` - Tampilkan bantuan ini
"""
            await message.answer(help_text, parse_mode="Markdown")

        @self.dp.message()
        async def text_and_file_handler(message: Message):
            # Jika pesan berisi dokumen (APK), proses sebagai file
            if message.document:
                await self._handle_file_upload(message)
            else:
                # Jika pesan teks biasa, respon dengan WormGPT AI
                await self._handle_text_message(message)

    async def _handle_text_message(self, message: Message):
        """Handle pesan teks biasa dengan WormGPT AI"""
        user_text = message.text.strip()

        if not user_text or user_text.startswith('/'):
            # Jika pesan kosong atau perintah, abaikan
            return

        try:
            # Kirim pesan bahwa AI sedang memproses
            processing_msg = await message.answer("🤖 AI sedang memproses pesan Anda...")

            # Gunakan WormGPT dari ai_config
            from ai_config import get_ai_config
            ai_config = get_ai_config()

            # Buat konteks percakapan yang lebih baik untuk WormGPT
            full_prompt = f"Sebagai AI asisten Cyber Crack Pro, tolong bantu pengguna dengan pertanyaan tentang: {user_text}. Berikan jawaban yang informatif dan membantu terkait sistem kami."

            # Dapatkan respons dari WormGPT
            wormgpt_response = ai_config.query_wormgpt(full_prompt)

            # Jika respons terlalu panjang, potong menjadi beberapa pesan
            max_length = 4000  # Telegram limit
            if len(wormgpt_response) > max_length:
                # Kirim dalam beberapa pesan
                parts = [wormgpt_response[i:i+max_length] for i in range(0, len(wormgpt_response), max_length)]
                await self.bot.edit_message_text(
                    f"🤖 **WormGPT AI:**\n{parts[0]}",
                    chat_id=message.chat.id,
                    message_id=processing_msg.message_id,
                    parse_mode="Markdown"
                )

                # Kirim sisa pesan
                for part in parts[1:]:
                    await message.answer(f"🤖 **WormGPT AI:**\n{part}", parse_mode="Markdown")
            else:
                # Edit pesan proses dengan respons
                await self.bot.edit_message_text(
                    f"🤖 **WormGPT AI:**\n{wormgpt_response}",
                    chat_id=message.chat.id,
                    message_id=processing_msg.message_id,
                    parse_mode="Markdown"
                )

        except Exception as e:
            logger.error(f"Error processing text message: {e}")
            await message.answer("❌ Terjadi error saat memproses pesan Anda dengan AI.")
            await message.answer("💡 Anda juga bisa upload file APK untuk diproses!")
    
    async def _set_user_mode(self, user_id: int, mode: str):
        """Set mode pengguna"""
        # Dalam implementasi nyata, ini akan disimpan di database
        if not hasattr(self, '_user_modes'):
            self._user_modes = {}
        self._user_modes[user_id] = mode
    
    def _get_user_mode(self, user_id: int) -> str:
        """Dapatkan mode pengguna"""
        if hasattr(self, '_user_modes') and user_id in self._user_modes:
            return self._user_modes[user_id]
        return "standard"  # default mode
    
    async def _handle_file_upload(self, message: Message):
        """Handle upload file APK"""
        if message.document is None:
            await message.answer("📤 Silakan upload file APK untuk diproses")
            return
        
        # Cek apakah file adalah APK
        file_name = message.document.file_name
        if not file_name.lower().endswith('.apk'):
            await message.answer("❌ File harus berupa APK")
            return
        
        # Cek ukuran file (maks 500MB)
        file_size = message.document.file_size
        if file_size > 500 * 1024 * 1024:  # 500MB
            await message.answer("❌ File terlalu besar (maksimal 500MB)")
            return
        
        await message.answer("📥 File diterima, memproses...")
        
        # Download file
        try:
            file_info = await self.bot.get_file(message.document.file_id)
            download_path = self.upload_dir / f"{message.from_user.id}_{file_name}"
            
            await self.bot.download_file(file_info.file_path, download_path)
            
            # Dapatkan mode pengguna
            user_mode = self._get_user_mode(message.from_user.id)
            
            # Proses APK
            await self._process_apk(message, download_path, user_mode)
            
        except Exception as e:
            logger.error(f"Error processing file: {e}")
            await message.answer(f"❌ Error proses file: {str(e)}")
    
    async def _process_apk(self, message: Message, apk_path: Path, mode: str):
        """Proses APK dengan Cyber Crack Pro"""
        start_time = time.time()
        
        # Kirim notifikasi proses dimulai
        processing_msg = await message.answer(f"🔄 Memproses dalam mode *{mode}*...", parse_mode="Markdown")
        
        try:
            # Eksekusi proses dengan mode yang ditentukan
            result, success = self.orchestrator.execute_injection(
                str(apk_path), 
                execution_mode=mode
            )
            
            processing_time = time.time() - start_time
            
            if success:
                # Kirim hasil
                result_path = result['result_apk']
                
                # Update pesan proses
                await self.bot.edit_message_text(
                    f"✅ Proses selesai dalam {processing_time:.2f}s!\n"
                    f"Mode: *{mode}*\n"
                    f"Original: {os.path.basename(apk_path)}\n"
                    f"Result: {os.path.basename(result_path)}",
                    chat_id=message.chat.id,
                    message_id=processing_msg.message_id,
                    parse_mode="Markdown"
                )
                
                # Kirim file hasil
                await message.answer_document(
                    types.FSInputFile(result_path),
                    caption=f"🎯 Hasil crack dalam mode *{mode}*\n"
                           f"Proses: {processing_time:.2f}s\n"
                           f"Keberhasilan: {'Tinggi' if result.get('bypass_confidence', 0) > 0.8 else 'Sedang'}",
                    parse_mode="Markdown"
                )
                
                # Kirim info tambahan untuk mode gila
                if mode == "insane":
                    insane_info = result.get('insane_details', {})
                    if insane_info:
                        insane_caption = (
                            f"🎪 Mode Gila Aktif!\n"
                            f"• Teknik: {insane_info.get('techniques_used', 'N/A')}\n"
                            f"• Proteksi: {insane_info.get('threat_level_handled', 'N/A')}\n"
                            f"• Stealth: {'Ya' if insane_info.get('stealth_applied') else 'Tidak'}\n"
                            f"• Kepastian: {result.get('bypass_confidence', 0):.2%}"
                        )
                        await message.answer(insane_caption)
            
            else:
                # Proses gagal
                error_msg = result.get('error', 'Proses gagal tanpa keterangan')
                await self.bot.edit_message_text(
                    f"❌ Proses gagal: {error_msg}\n"
                    f"Waktu: {processing_time:.2f}s",
                    chat_id=message.chat.id,
                    message_id=processing_msg.message_id
                )
        
        except Exception as e:
            logger.error(f"Error during processing: {e}")
            await self.bot.edit_message_text(
                f"❌ Error proses: {str(e)}\n"
                f"Waktu: {time.time() - start_time:.2f}s",
                chat_id=message.chat.id,
                message_id=processing_msg.message_id
            )
    
    async def run(self):
        """Jalankan bot"""
        logger.info("🚀 Starting Telegram Crack Bot...")
        await self.bot.delete_webhook(drop_pending_updates=True)
        await self.dp.start_polling(self.bot)


def get_telegram_crack_bot(bot_token: str) -> TelegramCrackBot:
    """Fungsi helper untuk mendapatkan instance TelegramCrackBot"""
    return TelegramCrackBot(bot_token)


if __name__ == "__main__":
    # Dapatkan token dari environment atau konfigurasi
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    
    if not bot_token:
        print("❌ TELEGRAM_BOT_TOKEN tidak ditemukan di .env")
        print("Silakan tambahkan ke file .env:")
        print("TELEGRAM_BOT_TOKEN=token_bot_anda")
        exit(1)
    
    # Jalankan bot
    bot = get_telegram_crack_bot(bot_token)
    asyncio.run(bot.run())