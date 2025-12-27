import telebot
import time
import sys
import config
import services     # Import fungsi database
import prompts      # Import fungsi AI (BARU)

bot = telebot.TeleBot(config.TELEGRAM_TOKEN)

print("🤖 Bot Utama Berjalan...")

@bot.message_handler(func=lambda message: True)
def handler(message):
    user_text = message.text
    username = message.from_user.username if message.from_user.username else "User"
    print(f"📩 {username}: {user_text}")
    
    bot.send_chat_action(message.chat.id, 'typing')

    # 1. Panggil Service AI dari file PROMPTS.PY
    hasil = prompts.tanya_gemini(user_text)

    if not hasil:
        bot.reply_to(message, "⚠️ Maaf, AI sedang error. Coba lagi nanti.")
        return

    tipe = hasil.get('tipe')

    # --- LOGIKA PERCABANGAN ---
    
    # KASUS 1: Simpan Transaksi
    if tipe == 'transaksi':
        services.simpan_transaksi(hasil['kategori'], hasil['jumlah'], hasil['keterangan'])
        emoji = "💰" if hasil['kategori'] == "Pemasukan" else "💸"
        bot.reply_to(message, f"✅ *Tersimpan!*\n{emoji} Rp {hasil['jumlah']:,}\n📝 {hasil['keterangan']}", parse_mode='Markdown')

    # KASUS 2: Tanya Total (Hanya Angka)
    elif tipe == 'tanya_total':
        bot.reply_to(message, "Sebentar, saya hitung totalnya... 🧮")
        total = services.hitung_total_saja()
        bot.reply_to(message, f"📊 *Total Pengeluaran Bulan Ini*\n💸 Rp {total:,}", parse_mode='Markdown')

    # KASUS 3: Tanya Rincian (List Item)
    elif tipe == 'tanya_rincian':
        bot.reply_to(message, "Sebentar, saya ambil catatannya... 📜")
        data_list = services.ambil_rincian_saja()
        
        if not data_list:
            bot.reply_to(message, "Belum ada pengeluaran bulan ini.")
        else:
            pesan = "📋 *Rincian Pengeluaran Bulan Ini:*\n"
            for i, item in enumerate(data_list, 1):
                # Format: 1. Beli Bakso (15,000)
                pesan += f"{i}. {item['ket']} ({item['jml']:,})\n"
            
            bot.reply_to(message, pesan, parse_mode='Markdown')

    else:
        bot.reply_to(message, "🤔 Maaf, saya cuma mengerti catat transaksi, tanya total, atau minta rincian.")

# Jalankan Bot
if __name__ == "__main__":
    while True:
        try:
            bot.polling(none_stop=True, interval=0, timeout=60)
        except Exception as e:
            print(f"⚠️ Error: {e}")
            time.sleep(5)