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

Pastikan server tetap berjalan, kemudian buka terminal kedua dan aktifkan virtual environment.

Jalankan pengujian menggunakan perintah:

```bash
python -m pytest -v
```

PyTest akan menjalankan health check terlebih dahulu untuk memastikan halaman login dapat diakses sebelum Selenium melakukan pengujian.

Jika berhasil, hasil pengujian akan menampilkan status `PASSED`.

## 6. Konfigurasi Environment Staging

Environment staging menggunakan GitHub Pages untuk menyediakan aplikasi web yang dapat diakses secara online oleh GitHub Actions.

Konfigurasi dilakukan melalui tahapan berikut:

1. Mengunggah aplikasi web ke repository GitHub.
2. Mengaktifkan GitHub Pages melalui menu Settings.
3. Memilih branch `main` dan folder root sebagai sumber deployment.
4. Memastikan halaman aplikasi dapat diakses melalui URL GitHub Pages.
5. Mengatur variabel environment melalui GitHub Repository Secrets.

Variabel environment yang digunakan:
- `STAGING_URL`: URL aplikasi staging.
- `TEST_USER`: username pengujian.
- `TEST_PASS`: password pengujian.

Pada workflow GitHub Actions, variabel `HEADLESS` diatur menjadi `true` agar browser berjalan tanpa tampilan antarmuka.

## 7. Proses Automation Testing

Pengujian dilakukan melalui dua tahapan utama:

### A. Health Check

Health check menggunakan library Requests untuk mengirim HTTP GET request ke halaman login.

Sistem memeriksa apakah aplikasi memberikan HTTP status code `200`. Jika aplikasi tidak dapat diakses, pengujian akan dihentikan sebelum Selenium dijalankan.

### B. Login Testing

Pengujian login menggunakan Selenium WebDriver dengan pendekatan Page Object Model (POM).

Tahapan pengujian:
1. Membuka halaman login.
2. Mengisi username.
3. Mengisi password.
4. Menekan tombol login.
5. Memastikan pengguna berhasil diarahkan ke halaman dashboard.

Pengujian dinyatakan berhasil apabila URL browser mengandung `dashboard.html`.

## 8. Integrasi GitHub Actions

GitHub Actions digunakan untuk menjalankan automation testing secara otomatis setiap kali terdapat push atau pull request ke repository.

Workflow disimpan pada:

```text
.github/workflows/test.yml
```

Tahapan workflow meliputi:
1. Checkout repository.
2. Menyiapkan Python.
3. Menginstal dependensi.
4. Membaca konfigurasi environment dari GitHub Secrets.
5. Menjalankan pengujian menggunakan PyTest.

Dengan integrasi ini, pengujian dapat dilakukan pada runner GitHub Actions tanpa harus menjalankan script secara manual di komputer lokal.

## 9. Hasil Pengujian

Pengujian telah dilakukan secara lokal dan melalui GitHub Actions.

### A. Pengujian Lokal

Hasil pengujian menggunakan perintah `python -m pytest -v`:

```text
tests/test_login.py::test_login_berhasil PASSED

1 passed
```

### B. Pengujian GitHub Actions

Hasil workflow Automation Test — Staging:

```text
tests/test_login.py::test_login_berhasil PASSED [100%]

1 passed in 12.03s
```

Status workflow: **Completed successfully**.

Hasil tersebut menunjukkan bahwa health check dan pengujian login berhasil dijalankan pada environment staging melalui GitHub Actions.

## 10. Kesimpulan

Implementasi automation testing berhasil dilakukan menggunakan Python, Selenium WebDriver, dan PyTest. Health check digunakan untuk memastikan aplikasi dapat diakses sebelum pengujian login dijalankan.

Integrasi GitHub Actions juga berhasil diterapkan sehingga pengujian dapat berjalan secara otomatis pada environment staging. Berdasarkan hasil pengujian, diperoleh 1 test berhasil tanpa kegagalan.