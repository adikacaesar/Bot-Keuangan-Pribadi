import google.generativeai as genai
import json
import config

# --- SETUP GEMINI ---
genai.configure(api_key=config.GEMINI_API_KEY)
# Pastikan modelnya sesuai (flash lebih cepat dan murah)
model = genai.GenerativeModel('gemini-2.5-flash') 

def tanya_gemini(text):
    prompt = f"""
    Analisis kalimat user: "{text}"
    Tugas: Klasifikasikan ke salah satu dari 3 tipe ini (Output JSON saja):
    
    1. KONDISI TRANSAKSI (User lapor pengeluaran/pemasukan)
       - Keywords: beli, jajan, bayar, dapat uang, gaji.
       - Output: {{ "tipe": "transaksi", "kategori": "Pemasukan"/"Pengeluaran", "jumlah": 1000, "keterangan": "..." }}
       
    2. KONDISI TANYA TOTAL (User tanya angka total/rekap)
       - Keywords: total, berapa habisnya, rekap pengeluaran.
       - Output: {{ "tipe": "tanya_total", "target": "bulan_ini" }}
       
    3. KONDISI TANYA RINCIAN (User minta daftar/list)
       - Keywords: apa saja, rincian, list, tampilkan, history, riwayat.
       - Output: {{ "tipe": "tanya_rincian", "target": "bulan_ini" }}
       
    Jika tidak paham/tidak relevan, Output: {{ "tipe": "invalid" }}
    """
    
    try:
        response = model.generate_content(prompt)
        # Bersihkan markdown json jika ada
        clean = response.text.replace('```json', '').replace('```', '').strip()
        return json.loads(clean)
    except Exception as e:
        print(f"❌ ERROR GEMINI: {e}")
        return None