import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ========================== DATABASE SETUP ==========================
def init_db():
    conn = sqlite3.connect("nilai_siswa.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_siswa TEXT,
            biologi INTEGER,
            fisika INTEGER,
            inggris INTEGER,
            prediksi_fakultas TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

# ========================== FUNGSI LOGIC ==========================
def hitung_prediksi(bio, fis, ing):
    nilai = {
        "Kedokteran": bio,
        "Teknik": fis,
        "Bahasa": ing
    }
    # ambil key dengan nilai terbesar
    return max(nilai, key=nilai.get)

def simpan_ke_db(nama, bio, fis, ing, prediksi):
    conn = sqlite3.connect("nilai_siswa.db")
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
        VALUES (?, ?, ?, ?, ?)
    """, (nama, bio, fis, ing, prediksi))

    conn.commit()
    conn.close()

# ========================== GUI TKINTER ==========================
root = tk.Tk()
root.title("Aplikasi Prediksi Fakultas")
root.geometry("400x500")
root.resizable(False, False)

judul_label = ttk.Label(root, text="Aplikasi Prediksi Fakultas", font=("Arial", 16, "bold"))
judul_label.pack(pady=20)

# ========================== INPUT FIELD ==========================
frame = ttk.Frame(root)
frame.pack(pady=10)

# Nama
ttk.Label(frame, text="Nama Siswa:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
entry_nama = ttk.Entry(frame, width=30)
entry_nama.grid(row=0, column=1, padx=5, pady=5)

# Biologi
ttk.Label(frame, text="Nilai Biologi:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
entry_bio = ttk.Entry(frame, width=20)
entry_bio.grid(row=1, column=1, padx=5, pady=5)

# Fisika
ttk.Label(frame, text="Nilai Fisika:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
entry_fis = ttk.Entry(frame, width=20)
entry_fis.grid(row=2, column=1, padx=5, pady=5)

# Inggris
ttk.Label(frame, text="Nilai Inggris:").grid(row=3, column=0, sticky="w", padx=5, pady=5)
entry_ing = ttk.Entry(frame, width=20)
entry_ing.grid(row=3, column=1, padx=5, pady=5)

# ========================== TOMBOL ==========================
def submit_data():
    try:
        nama = entry_nama.get()
        bio = int(entry_bio.get())
        fis = int(entry_fis.get())
        ing = int(entry_ing.get())

        if nama == "":
            messagebox.showerror("Error", "Nama tidak boleh kosong")
            return

        prediksi = hitung_prediksi(bio, fis, ing)

        simpan_ke_db(nama, bio, fis, ing, prediksi)

        hasil_label.config(text=f"Hasil Prediksi: {prediksi}", foreground="blue")
        messagebox.showinfo("Sukses", "Data berhasil disimpan ke database!")

    except ValueError:
        messagebox.showerror("Error", "Nilai harus berupa angka!")

btn_submit = ttk.Button(root, text="Submit Nilai", command=submit_data)
btn_submit.pack(pady=20)

# Hasil prediksi
hasil_label = ttk.Label(root, text="", font=("Arial", 12, "italic"))
hasil_label.pack()

# Jalankan GUI
root.mainloop()
