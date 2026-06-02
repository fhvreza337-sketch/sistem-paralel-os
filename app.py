import threading
import time
import os

# VARIABEL GLOBAL UNTUK MENYIMPAN HASIL
hasil_thread1 = {}
hasil_thread2 = {}

# THREAD 1

def proses_file1():

    # memanggil variabel global 
    global hasil_thread1

    nama_file = "data.txt"

    if not os.path.exists(nama_file):
        hasil_thread1["error"] = f"{nama_file} tidak ditemukan"
        return
    
    # membuka file hanya untuk membaca berkas
    with open(nama_file, "r") as f:
        isi = f.read()

    # proses perhitungan
    jumlah_kata = len(isi.split())
    jumlah_huruf = len(isi)

    # simulasi proses
    for i in range(3):
        print(f"[THREAD-1] Memproses {nama_file}...")
        time.sleep(1)

    # simpan hasil
    hasil_thread1 = {
        "file": nama_file,
        "jumlah_kata": jumlah_kata,
        "jumlah_huruf": jumlah_huruf
    }

# THREAD 2

def proses_file2():

    global hasil_thread2

    nama_file = "data.txt"

    if not os.path.exists(nama_file):
        hasil_thread2["error"] = f"{nama_file} tidak ditemukan"
        return

    with open(nama_file, "r") as f:
        isi = f.read()

    # proses perhitungan
    jumlah_baris = len(isi.splitlines())
    jumlah_kalimat = isi.count(".")

    # simulasi proses
    for i in range(3):
        print(f"[THREAD-2] Memproses {nama_file}...")
        time.sleep(1)

    # simpan hasil
    hasil_thread2 = {
        "file": nama_file,
        "jumlah_baris": jumlah_baris,
        "jumlah_kalimat": jumlah_kalimat
    }

# MEMBUAT THREAD
t1 = threading.Thread(target=proses_file1)
t2 = threading.Thread(target=proses_file2)

t1.start()
t2.start()

t1.join()
t2.join()


print("\n========== HASIL AKHIR ==========")

# hasil thread 1
if "error" in hasil_thread1:
    print(f"[THREAD-1] ERROR : {hasil_thread1['error']}")
else:
    print("\n--- HASIL THREAD 1 ---")
    print(f"File           : {hasil_thread1['file']}")
    print(f"Jumlah kata    : {hasil_thread1['jumlah_kata']}")
    print(f"Jumlah huruf   : {hasil_thread1['jumlah_huruf']}")

# hasil thread 2
if "error" in hasil_thread2:
    print(f"[THREAD-2] ERROR : {hasil_thread2['error']}")
else:
    print("\n--- HASIL THREAD 2 ---")
    print(f"File              : {hasil_thread2['file']}")
    print(f"Jumlah baris      : {hasil_thread2['jumlah_baris']}")
    print(f"Jumlah kalimat    : {hasil_thread2['jumlah_kalimat']}")

print("\n[SELESAI] Semua proses paralel selesai")