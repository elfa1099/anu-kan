# anu-kan
dont trust everythink
# 🤖 Chatbot Kampus (Python + JSON + API)

## 📌 Deskripsi

Project ini adalah chatbot sederhana berbasis Python yang menggunakan dataset dari file JSON. Chatbot ini mampu menjawab pertanyaan seputar informasi kampus seperti jadwal kuliah, lokasi fasilitas, dan layanan akademik.

Chatbot juga dapat dikembangkan dengan integrasi API agar mampu memberikan jawaban yang lebih fleksibel dan cerdas.

---

## 🚀 Fitur

* ✅ Menggunakan dataset lokal (`data.json`)
* ✅ Respon cepat berbasis keyword
* ✅ Bisa dikembangkan dengan API (AI / Flask)
* ✅ Mudah dimodifikasi dan dikembangkan
* ✅ Cocok untuk pembelajaran NLP dasar

---

## 🗂️ Struktur Project

```
UKMpemograman/
│
├── chatbot.py      # Program utama chatbot
├── data.json       # Dataset pertanyaan & jawaban
├── README.md       # Dokumentasi project
└── venv/           # Virtual environment (opsional)
```

---

## ⚙️ Instalasi

### 1. Clone / Download Project

```bash
git clone <repo-url>
cd UKMpemograman
```

### 2. Buat Virtual Environment (Disarankan)

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependency

```bash
pip install requests
```

---

## ▶️ Cara Menjalankan

```bash
python chatbot.py
```

---

## 💡 Cara Kerja

1. User memasukkan pertanyaan
2. Program mencari jawaban di `data.json`
3. Jika ditemukan → tampilkan jawaban
4. Jika tidak → bisa dikembangkan untuk:

   * fallback ke API AI
   * atau respon default

---

## 🔌 Pengembangan (API)

### 1. Integrasi API AI

Chatbot bisa dihubungkan ke API seperti OpenAI untuk jawaban lebih pintar.

Contoh:

```python
def tanya_ai(prompt):
    # kirim ke API
    return response
```

---

### 2. Membuat API Sendiri (Flask)

```bash
pip install flask
```

Contoh endpoint:

```
POST /chat
```

---

## 🛠️ Teknologi

* Python 3
* JSON
* Requests (untuk API)
* Flask (opsional)
* Virtual Environment (venv)

---

## ⚠️ Catatan

* Jangan hardcode API Key di code publik
* Gunakan virtual environment untuk menghindari error dependency
* Pastikan path file benar (hindari spasi pada folder)

---

## 🎯 Rencana Pengembangan

* [ ] Tambah NLP (TF-IDF / cosine similarity)
* [ ] GUI dengan Tkinter
* [ ] Web interface
* [ ] Database (SQLite / MongoDB)
* [ ] Logging percakapan

---

## 👨‍💻 Author

Dibuat untuk pembelajaran dan pengembangan chatbot sederhana.

---

## 📄 Lisensi

Bebas digunakan untuk pembelajaran dan pengembangan.
