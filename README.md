# The_shoter
# 鈼� Marhaban v4.3.1

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![GUI Framework](https://img.shields.io/badge/UI-CustomTkinter-darkblue.svg)](https://github.com/TomSchimansky/CustomTkinter)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**Marhaban** adalah aplikasi desktop modern berbasis Python yang dirancang khusus untuk mempermudah dan mempercepat proses kurasi, penyortiran, serta pengarsipan foto ke dalam berbagai folder kustom secara dinamis. Cocok untuk fotografer, kreator konten, atau siapa saja yang ingin merapikan tumpukan foto secepat kilat!

Created with 鉂わ笍 by **Hiyaki Fuji**

---

## 鈿� Fitur Utama

*   **馃搧 Manajemen Folder Dinamis:** Buat hingga 8 folder tujuan kustom langsung dari dalam aplikasi tanpa perlu keluar dari GUI.
*   **馃搳 Statistik Real-Time:** Pantau jumlah foto yang berhasil dipindahkan ke masing-masing folder secara langsung di sidebar kiri.
*   **馃攳 Advanced Viewport (Zoom & Pan):**
    *   Lakukan **Zoom In/Out** secara fleksibel menggunakan kombinasi `Ctrl + Scroll Mouse`.
    *   Geser posisi foto (**Panning**) yang sedang dizoom dengan cara **Klik Kiri Tahan & Drag**.
*   **鈱笍 Navigasi Full Keyboard (Shortcuts):** Alur kerja super cepat dengan mengandalkan tombol angka dan navigasi keyboard tanpa menyentuh mouse.
*   **鈫╋笍 Sistem Undo Instan:** Salah memasukkan foto ke folder? Cukup tekan `Ctrl + Z` untuk mengembalikan foto ke daftar antrean semula.

---

## 馃摜 Cara Download & Instalasi

Pilih salah satu cara di bawah ini yang paling memudahkan Anda:

### Cara 1: Menggunakan Versi Portable (`.exe`) 鈥� *Sangat Direkomendasikan untuk Pengguna Umum*
Anda **tidak perlu** menginstal Python maupun pustaka tambahan lainnya.
1. Pergi ke bagian **[Releases](https://github.com/hiyaki212/The_hsoter/releases)** di sebelah kanan halaman ini.
2. Unduh file `Marhaban_v4.3.1.exe`.
3. Klik dua kali pada file `.exe` yang sudah diunduh untuk langsung menjalankan aplikasi!

---

### Cara 2: Menjalankan dari Source Code (`.py`) 鈥� *Untuk Developer*
Pastikan Anda sudah menginstal Python (versi 3.8 ke atas) di komputer Anda, kemudian instal dependensi yang diperlukan melalui terminal:

```bash
pip install customtkinter pillow

```bash
python marhaban_v4.3.1.py
