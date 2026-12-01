# Implementasi Automation Testing Project

## 1. Deskripsi Proyek

Proyek ini merupakan implementasi automation testing menggunakan Python, Selenium WebDriver, dan PyTest. Pengujian dilakukan pada aplikasi web sederhana berupa halaman login untuk memastikan aplikasi dapat diakses dan fungsi login berjalan dengan baik.

Proyek ini juga menerapkan health check serta integrasi GitHub Actions untuk menjalankan pengujian secara otomatis pada environment staging.

## 2. Tujuan Pengujian

Tujuan dari implementasi proyek ini adalah:
- Memastikan aplikasi dapat diakses sebelum pengujian dimulai.
- Memastikan fungsi login berjalan sesuai harapan.
- Memastikan pengguna berhasil diarahkan ke halaman dashboard setelah login.
- Mengimplementasikan automation testing menggunakan Selenium dan PyTest.
- Menjalankan pengujian secara otomatis melalui GitHub Actions.
- Mendokumentasikan konfigurasi environment dan hasil pengujian.

## 3. Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| Python 3.13 | Bahasa pemrograman |
| Selenium WebDriver | Mengotomatisasi interaksi dengan browser |
| PyTest | Menjalankan dan mengelola pengujian |
| Requests | Melakukan HTTP request untuk health check |
| python-dotenv | Membaca konfigurasi dari file `.env` |
| Google Chrome | Browser untuk pengujian |
| Git dan GitHub | Mengelola kode sumber |
| GitHub Pages | Menyediakan aplikasi web pada environment staging |
| GitHub Actions | Menjalankan automation testing secara otomatis |

## 4. Struktur Proyek

Struktur folder proyek automation testing adalah sebagai berikut:

```text
project-implementasi/
├── .github/
│   └── workflows/
│       └── test.yml
├── data/
├── pages/
│   └── login_page.py
├── reports/
│   └── .gitkeep
├── tests/
│   └── test_login.py
├── .env
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── index.html
├── login.html
└── dashboard.html
```

Keterangan:
- `.github/workflows/`: menyimpan konfigurasi workflow GitHub Actions.
- `data/`: menyediakan folder untuk menyimpan data pengujian.
- `pages/`: menyimpan implementasi Page Object Model (POM).
- `reports/`: menyediakan folder untuk menyimpan laporan pengujian.
- `tests/`: menyimpan script automation testing.
- `.env`: menyimpan konfigurasi environment lokal.
- `.env.example`: menyediakan contoh konfigurasi environment.
- `.gitignore`: menentukan file dan folder yang tidak diunggah ke GitHub.
- `requirements.txt`: menyimpan daftar dependensi Python.
- `login.html`: halaman login yang diuji.
- `dashboard.html`: halaman tujuan setelah login berhasil.
- `index.html`: halaman utama aplikasi web.

## 5. Langkah Instalasi

### A. Prasyarat

Sebelum menjalankan proyek, pastikan perangkat sudah memiliki:
- Python 3.13 atau versi yang kompatibel.
- Visual Studio Code.
- Google Chrome.
- Git.
- Koneksi internet.

### B. Setup Virtual Environment

Buka terminal pada folder utama proyek, kemudian buat virtual environment menggunakan perintah:

```bash
python -m venv venv
```

Aktifkan virtual environment menggunakan PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Jika berhasil, terminal akan menampilkan tanda `(venv)`.

### C. Instalasi Dependensi

Pastikan virtual environment sudah aktif, kemudian instal seluruh dependensi menggunakan perintah:

```bash
pip install -r requirements.txt
```

Dependensi yang digunakan meliputi Selenium, PyTest, Requests, dan python-dotenv.

### D. Konfigurasi Environment

Buat file `.env` berdasarkan `.env.example`, kemudian sesuaikan konfigurasi berikut:

```env
BASE_URL=http://localhost:8000
TEST_USER=admin
TEST_PASS=admin123
BROWSER=chrome
HEADLESS=false
```

Konfigurasi tersebut digunakan untuk menjalankan pengujian secara lokal.

### E. Cara Menjalankan Test

Jalankan server lokal pada terminal pertama:

```bash
python -m http.server 8000
```

Pastikan server