import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
import config

# --- SETUP KONEKSI GOOGLE SHEETS ---
try:
    scope = ["https://spreadsheets.google.com/feeds", 'https://www.googleapis.com/auth/spreadsheets',
             "https://www.googleapis.com/auth/drive.file", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name(config.CREDENTIALS_FILE, scope)
    client = gspread.authorize(creds)
    sheet = client.open(config.SHEET_NAME).sheet1
    print("✅ Service: Database Connected")
except Exception as e:
    print(f"❌ Service Error: Gagal konek DB - {e}")

# --- KUMPULAN FUNGSI DATABASE ---

def simpan_transaksi(kategori, jumlah, keterangan):
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Format baris: [Tanggal, Pemasukan, Pengeluaran, Keterangan]
    if kategori == "Pemasukan":
        row = [waktu, jumlah, "", keterangan]
    else:
        row = [waktu, "", jumlah, keterangan]
    sheet.append_row(row)

def hitung_total_saja():
    """Hanya mengembalikan angka total pengeluaran bulan ini"""
    data = sheet.get_all_values()[1:] # Skip header
    total = 0
    now = datetime.now()
    
    for row in data:
        try:
            tgl = datetime.strptime(row[0], "%Y-%m-%d %H:%M:%S")
            if tgl.month == now.month and tgl.year == now.year:
                # Cek kolom Pengeluaran (Index 2)
                if row[2]: 
                    total += int(str(row[2]).replace(',', ''))
        except:
            continue
    return total

def ambil_rincian_saja():
    """Mengembalikan LIST (Daftar) pengeluaran bulan ini"""
    data = sheet.get_all_values()[1:]
    rincian = []
    now = datetime.now()
    
    for row in data:
        try:
            tgl = datetime.strptime(row[0], "%Y-%m-%d %H:%M:%S")
            if tgl.month == now.month and tgl.year == now.year:
                # Jika kolom Pengeluaran (Index 2) ada isinya
                if row[2]:
                    rincian.append({
                        "ket": row[3], # Keterangan
                        "jml": int(str(row[2]).replace(',', '')) # Nominal
                    })
        except:
            continue
    return rincian