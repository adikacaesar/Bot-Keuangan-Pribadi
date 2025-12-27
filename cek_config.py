import config

print("--- DIAGNOSIS KONFIGURASI ---")
print(f"1. Token Telegram terbaca? : {config.TELEGRAM_TOKEN}")
print(f"2. API Key Gemini terbaca? : {config.GEMINI_API_KEY}")
print(f"3. Sheet Name terbaca?     : {config.SHEET_NAME}")
print("-----------------------------")

if config.TELEGRAM_TOKEN is None:
    print("❌ BAHAYA: Token Telegram terbaca sebagai 'None'. Cek nama variabel di .env!")
elif " " in config.TELEGRAM_TOKEN:
    print("❌ BAHAYA: Ada spasi di dalam Token Telegram!")
else:
    print("✅ Format terlihat aman. Coba jalankan main.py lagi.")