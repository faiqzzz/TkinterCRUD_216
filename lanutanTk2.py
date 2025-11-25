import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ========================== DATABASE SETUP ==========================
def init_db():
    conn = sqlite3.connect("nilai_siswa.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY,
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

# ========================== FUNGSI PREDIKSI ==========================
def hitung_prediksi(bio, fis, ing):
    if bio == fis == ing:
        return "Belum dapat diprediksi"

    nilai = {
        "Kedokteran": bio,
        "Teknik": fis,
        "Bahasa": ing
    }
    return max(nilai, key=nilai.get)


# ========================== CRUD FUNCTION ==========================
def simpan_data():
    try:
        id_val = int(entry_id.get())
        nama = entry_nama.get()
        bio = int(entry_bio.get())
        fis = int(entry_fis.get())
        ing = int(entry_ing.get())

        if nama == "":
            messagebox.showerror("Error", "Nama tidak boleh kosong!")
            return

        prediksi = hitung_prediksi(bio, fis, ing)

        conn = sqlite3.connect("nilai_siswa.db")
        cur = conn.cursor()

        cur.execute("INSERT INTO nilai_siswa VALUES (?, ?, ?, ?, ?, ?)",
                    (id_val, nama, bio, fis, ing, prediksi))

        conn.commit()
        conn.close()

        load_data()
        reset_form()

        messagebox.showinfo("Sukses", "Data berhasil ditambahkan!")

    except ValueError:
        messagebox.showerror("Error", "ID dan nilai harus berupa angka!")
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "ID sudah digunakan!")

def update_data():
    try:
        id_val = int(entry_id.get())
        nama = entry_nama.get()
        bio = int(entry_bio.get())
        fis = int(entry_fis.get())
        ing = int(entry_ing.get())

        prediksi = hitung_prediksi(bio, fis, ing)

        conn = sqlite3.connect("nilai_siswa.db")
        cur = conn.cursor()

        cur.execute("""
            UPDATE nilai_siswa SET nama_siswa=?, biologi=?, fisika=?, inggris=?, prediksi_fakultas=?
            WHERE id=?
        """, (nama, bio, fis, ing, prediksi, id_val))

        conn.commit()
        conn.close()

        load_data()
        reset_form()

        messagebox.showinfo("Sukses", "Data berhasil diupdate!")

    except ValueError:
        messagebox.showerror("Error", "Input angka tidak valid!")

def delete_data():
    try:
        id_val = int(entry_id.get())

        conn = sqlite3.connect("nilai_siswa.db")
        cur = conn.cursor()

        cur.execute("DELETE FROM nilai_siswa WHERE id=?", (id_val,))
        conn.commit()
        conn.close()

        load_data()
        reset_form()

        messagebox.showinfo("Sukses", "Data berhasil dihapus!")

    except ValueError:
        messagebox.showerror("Error", "ID harus berupa angka!")

def reset_form():
    entry_id.delete(0, tk.END)
    entry_nama.delete(0, tk.END)
    entry_bio.delete(0, tk.END)
    entry_fis.delete(0, tk.END)
    entry_ing.delete(0, tk.END)

def reset_database():
    conn = sqlite3.connect("nilai_siswa.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM nilai_siswa")
    conn.commit()
    conn.close()
    load_data()
    reset_form()
    messagebox.showinfo("Reset DB", "Seluruh data berhasil dihapus!")


# ========================== GUI SETUP ==========================
root = tk.Tk()
root.title("Aplikasi Prediksi Fakultas")
root.geometry("700x650")
root.configure(bg="purple")  # BACKGROUND MERAH

# Title
judul = tk.Label(root, text="Aplikasi Prediksi Fakultas",
                 font=("Arial", 20, "bold"), bg="yellow", fg="black")
judul.pack(pady=15)

# ========================== INPUT FRAME ==========================
frame = tk.Frame(root, bg="pink")
frame.pack(pady=10)

label_style = {"bg": "black", "fg": "white", "font": ("Arial", 11, "bold")}

# ID
tk.Label(frame, text="ID:", **label_style).grid(row=0, column=0, padx=10, pady=8)
entry_id = tk.Entry(frame, width=25, justify="center")
entry_id.grid(row=0, column=1)

# Nama
tk.Label(frame, text="Nama Siswa:", **label_style).grid(row=1, column=0, padx=10, pady=8)
entry_nama = tk.Entry(frame, width=25, justify="center")
entry_nama.grid(row=1, column=1)

# BIO
tk.Label(frame, text="Nilai Biologi:", **label_style).grid(row=2, column=0, padx=10, pady=8)
entry_bio = tk.Entry(frame, width=25, justify="center")
entry_bio.grid(row=2, column=1)

# FIS
tk.Label(frame, text="Nilai Fisika:", **label_style).grid(row=3, column=0, padx=10, pady=8)
entry_fis = tk.Entry(frame, width=25, justify="center")
entry_fis.grid(row=3, column=1)

# ING
tk.Label(frame, text="Nilai Inggris:", **label_style).grid(row=4, column=0, padx=10, pady=8)
entry_ing = tk.Entry(frame, width=25, justify="center")
entry_ing.grid(row=4, column=1)

# ========================== BUTTONS ==========================
btn_frame = tk.Frame(root, bg="yellow")
btn_frame.pack(pady=10)

btn_simpan = ttk.Button(btn_frame, text="Insert", command=simpan_data)
btn_update = ttk.Button(btn_frame, text="Update", command=update_data)
btn_delete = ttk.Button(btn_frame, text="Delete", command=delete_data)
btn_reset = ttk.Button(btn_frame, text="Reset Form", command=reset_form)
btn_reset_db = ttk.Button(btn_frame, text="Reset Database", command=reset_database)

btn_simpan.grid(row=0, column=0, padx=8)
btn_update.grid(row=0, column=1, padx=8)
btn_delete.grid(row=0, column=2, padx=8)
btn_reset.grid(row=0, column=3, padx=8)
btn_reset_db.grid(row=0, column=4, padx=8)

# ========================== TABLE ==========================
table_frame = tk.Frame(root)
table_frame.pack(pady=20)

columns = ("ID", "Nama", "Biologi", "Fisika", "Inggris", "Prediksi")
tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=110, anchor="center")  # Semua kolom ukuran sama & center

tree.pack()

def load_data():
    for row in tree.get_children():
        tree.delete(row)

    conn = sqlite3.connect("nilai_siswa.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM nilai_siswa")
    rows = cur.fetchall()
    conn.close()

    for row in rows:
        tree.insert("", tk.END, values=row)

load_data()

root.mainloop()
