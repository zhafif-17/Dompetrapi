# Dompetrapi

TUGAS UAS-STRUKTUR DATA

# DompetRapi

Sistem Manajemen Keuangan Pribadi dan Pengelolaan Anggaran berbasis web.
Dibangun dengan **Flask + MySQL** untuk memenuhi project UAS mata kuliah
Struktur Data, dengan implementasi manual Doubly Linked List, Hash Table,
Queue, Linear/Binary Search, dan Merge/Insertion Sort.

Status: **sudah diverifikasi berjalan end-to-end** (registrasi, login, CRUD
transaksi, anggaran, antrean transaksi terjadwal, pencarian, dan pengurutan)
terhadap MySQL 8 yang sesungguhnya pada saat project ini dibuat.

---

## 1. Teknologi

- Backend: Python, Flask, Flask-SQLAlchemy, Flask-Login, Flask-Migrate, Flask-WTF (CSRF), Werkzeug Security
- Database: **MySQL 8.x** (PyMySQL driver, InnoDB, utf8mb4) — tidak menggunakan SQLite
- Frontend: Tailwind CSS (CDN), Chart.js, Lucide Icons, Jinja2, JavaScript vanilla

## 2. Struktur Folder

```
dompetrapi/
├── app/
│   ├── data_structures/   # Doubly Linked List, Hash Table, Queue (manual)
│   ├── algorithms/         # Linear/Binary Search, Merge/Insertion Sort (manual)
│   ├── services/           # Menjembatani MySQL <-> struktur data & algoritma
│   ├── routes/              # Blueprint Flask (auth, dashboard, transaksi, dst)
│   ├── templates/          # Jinja2 + Tailwind
│   ├── static/             # CSS & JS
│   ├── models.py           # Model SQLAlchemy (Users, Categories, Transactions, Budgets, ScheduledTransactions)
│   └── __init__.py          # App factory
├── migrations/              # Flask-Migrate (sudah berisi migration awal yang teruji)
├── tests/                   # Unit test untuk struktur data & algoritma (41 test, semua PASSED)
├── config.py
├── run.py
├── requirements.txt
└── .env.example
```

## 3. Instalasi & Menjalankan (XAMPP atau MySQL Server mandiri)

### a. Siapkan database MySQL

Lewat phpMyAdmin / MySQL Workbench / CLI:

```sql
CREATE DATABASE dompetrapi CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### b. Siapkan virtual environment & dependencies

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### c. Konfigurasi environment

```bash
cp .env.example .env
# Edit .env, sesuaikan DATABASE_URL dengan user/password MySQL kamu, contoh:
# DATABASE_URL=mysql+pymysql://root:@localhost:3306/dompetrapi?charset=utf8mb4
```

### d. Migrasi database

Project ini sudah menyertakan migration awal di `migrations/versions/`,
jadi langsung jalankan:

```bash
flask db upgrade
```

(Jika ingin membuat ulang dari nol: hapus folder `migrations/`, lalu jalankan
`flask db init`, `flask db migrate -m "initial schema"`, `flask db upgrade`.)

### e. Jalankan aplikasi

```bash
flask run
```

Buka `http://127.0.0.1:5000`, lalu **Daftar** akun baru — kategori
default (Makanan, Transportasi, Gaji, dsb.) otomatis dibuatkan.

## 4. Menjalankan Unit Test

Seluruh struktur data dan algoritma diuji secara terpisah (tidak butuh MySQL):

```bash
pytest tests/ -v
```

41 test mencakup: list/queue kosong, satu elemen, banyak elemen, data
duplikat, collision hash table, data tidak ditemukan, dan nominal/tanggal sama.

## 5. Di Mana Letak Implementasi Struktur Data & Algoritma

| Konsep                         | File                                 | Dipakai di                                                       |
| ------------------------------ | ------------------------------------ | ---------------------------------------------------------------- |
| Doubly Linked List             | `app/data_structures/linked_list.py` | `TransactionService.build_linked_list()`, halaman `/demo`        |
| Hash Table (separate chaining) | `app/data_structures/hash_table.py`  | `BudgetService.build_hash_table()`, halaman `/budgets` & `/demo` |
| Queue (FIFO)                   | `app/data_structures/queue.py`       | `ScheduledService` (`/scheduled`), halaman `/demo`               |
| Linear Search                  | `app/algorithms/searching.py`        | `/demo/search`                                                   |
| Binary Search                  | `app/algorithms/searching.py`        | `/demo/search` (mode "binary", berdasarkan ID)                   |
| Merge Sort                     | `app/algorithms/sorting.py`          | `/transactions`, `/demo/sort`                                    |
| Insertion Sort                 | `app/algorithms/sorting.py`          | `/transactions`, `/demo/sort`                                    |

Semua struktur data dibangun ulang (_rebuild_) dari hasil query MySQL setiap
kali dipakai — bukan disimpan permanen di memori — sehingga selalu konsisten
dengan data di database.

## 6. Login Default

Tidak ada akun bawaan (sesuai praktik keamanan yang baik). Buat akun sendiri
lewat halaman **Daftar** — 9 kategori pengeluaran dan 7 kategori pemasukan
default akan otomatis tersedia untuk akun tersebut.

## 7. Catatan Pengembangan Lanjutan

Scope aplikasi ini sudah mencakup seluruh modul wajib di spesifikasi (auth,
dashboard, transaksi, kategori, anggaran, transaksi terjadwal, laporan,
halaman demonstrasi struktur data). Jika untuk keperluan presentasi UAS kamu
ingin menambah: export laporan ke PDF/Excel, notifikasi email, atau halaman
pengaturan profil — struktur service-layer yang modular membuat ini mudah
ditambahkan tanpa mengubah fondasi yang ada.
