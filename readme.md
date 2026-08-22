# **"Core ETL Architecture: A Simplified Approach to Data Integration"**

---

## 📝 Catatan Pengembangan & Area Perbaikan

Berdasarkan review dari Dicoding untuk kelas *Belajar Fundamental Pemrosesan Data*, proyek ETL Pipeline ini telah berhasil memenuhi kriteria utama dengan nilai akhir 4 Bintang. Berikut adalah rangkuman pencapaian dan rencana pengembangan selanjutnya untuk meningkatkan kualitas kode:

### ✅ Pencapaian Utama
- **Modular Code**: Implementasi prinsip kode modular pada pipeline ETL (Extract, Transform, Load) telah mencapai level *Advanced*.
- **Unit Testing**: Penerapan unit test untuk memastikan integritas data dan logika transformasi berjalan dengan baik.
- **Penyimpanan Data**: Berhasil menyimpan hasil transformasi ke dalam format CSV dengan struktur yang rapi.

### 🎯 Target Pengembangan Selanjutnya

#### 1. **Keamanan Konfigurasi (Environment Variables)**
Saat ini, variabel sensitif seperti *credentials* database atau *Spreadsheet ID* masih tertanam langsung di dalam modul kode. Untuk meningkatkan keamanan dan kemudahan maintenance:
- Akan mengimplementasikan library **`python-dotenv`**.
- Memindahkan semua *credentials* ke file `.env` agar tidak terekspos di repository publik.
- Memudahkan pengelolaan konfigurasi secara terpusat tanpa perlu mengubah kode inti.

#### 2. **Integrasi Multi-Repository (Google Sheets)**
Untuk mewujudkan konsep "sekali proses, tersimpan di banyak tempat", akan dilakukan ekspansi penyimpanan data:
- Mengintegrasikan penyimpanan hasil transformasi ke **Google Sheets**.
- Beralih menggunakan library **`gspread`** sebagai alternatif dari `googleapiclient`.
- **Alasan**: `gspread` memungkinkan akses spreadsheet via nama/URL (tanpa perlu manual input ID), menyederhanakan operasi CRUD, dan integrasi yang lebih bersih dengan Pandas DataFrame tanpa konversi JSON manual.

#### 3. **Peningkatan Kualitas Kode (Code Quality)**
Meskipun kode saat ini sudah bersih, akan diterapkan standar industri yang lebih ketat:
- Menerapkan **PEP 8 – Style Guide for Python Code** secara konsisten.
- Menggunakan alat bantu linter seperti **Flake8** atau **Pylint** untuk mendeteksi *code smell* dan menjaga konsistensi gaya penulisan.

#### 4. **Dokumentasi Komprehensif**
Untuk memudahkan pembacaan kode oleh diri sendiri di masa depan maupun tim lain:
- Menambahkan **Docstrings** (mengikuti standar PEP 257) pada setiap fungsi dan kelas untuk menjelaskan tujuan, parameter, dan nilai kembalian.
- Memperbarui dokumentasi eksternal di README ini secara berkala seiring perkembangan fitur.

#### 5. **Implementasi Logging System**
Menggantikan penggunaan `print()` untuk debugging dengan modul **`logging`** bawaan Python:
- Memungkinkan pengaturan level pesan (*INFO, WARNING, ERROR*).
- Fitur penyimpanan log ke file untuk audit trail.
- Lebih fleksibel untuk kebutuhan produksi karena output log bisa dimatikan/diatur tanpa menghapus kode.

---

### 📊 Roadmap Improvement

| Prioritas | Task | Status |
|-----------|------|--------|
| 🔴 High | Implementasi `python-dotenv` untuk keamanan credentials | ⏳ Pending |
| 🔴 High | Integrasi Google Sheets menggunakan `gspread` | ⏳ Pending |
| 🟡 Medium | Refactoring kode sesuai standar PEP 8 | ⏳ Pending |
| 🟡 Medium | Penambahan Docstrings pada seluruh modul | ⏳ Pending |
| 🟢 Low | Migrasi dari `print()` ke `logging` module | ⏳ Pending |

---

> **Note**: Proyek ini merupakan submission lulus untuk kelas *Belajar Fundamental Pemrosesan Data* di Dicoding. Saran dari reviewer digunakan sebagai panduan untuk terus meningkatkan kualitas engineering dan best practices dalam pemrosesan data.

