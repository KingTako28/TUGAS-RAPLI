# Program Perpustakaan Sederhana dengan Bubble Sort

# Data awal buku
buku_list = [
    {"judul": "Algoritma dan Pemrograman", "stok": 3},
    {"judul": "Struktur Data", "stok": 2},
    {"judul": "Basis Data", "stok": 4},
    {"judul": "Jaringan Komputer", "stok": 1}
]

# Fungsi Bubble Sort berdasarkan judul buku
def bubble_sort_buku(data):
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j]["judul"] > data[j + 1]["judul"]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data

# Fungsi menampilkan buku
def tampilkan_buku():
    print("\n=== DAFTAR BUKU ===")
    sorted_buku = bubble_sort_buku(buku_list)
    for i, buku in enumerate(sorted_buku):
        print(f"{i+1}. {buku['judul']} (Stok: {buku['stok']})")

# Fungsi tambah buku
def tambah_buku():
    judul = input("Masukkan judul buku: ")
    stok = int(input("Masukkan jumlah stok: "))
    
    buku_list.append({"judul": judul, "stok": stok})
    print("Buku berhasil ditambahkan!")

# Fungsi pinjam buku
def pinjam_buku():
    tampilkan_buku()
    
    pilihan = int(input("Pilih nomor buku yang ingin dipinjam: ")) - 1
    
    if pilihan >= 0 and pilihan < len(buku_list):
        if buku_list[pilihan]["stok"] > 0:
            # Input data diri
            print("\n=== DATA PEMINJAM ===")
            nama = input("Nama: ")
            nim = input("NIM: ")
            alamat = input("Alamat: ")
            
            buku_list[pilihan]["stok"] -= 1
            
            print("\n=== BUKU BERHASIL DIPINJAM ===")
            print(f"Nama   : {nama}")
            print(f"NIM    : {nim}")
            print(f"Alamat : {alamat}")
            print(f"Buku   : {buku_list[pilihan]['judul']}")
        else:
            print("Stok buku habis!")
    else:
        print("Pilihan tidak valid!")

# Menu utama
def menu():
    while True:
        print("\n=== SISTEM PERPUSTAKAAN ===")
        print("1. Tampilkan Buku")
        print("2. Tambah Buku")
        print("3. Pinjam Buku")
        print("4. Keluar")
        
        pilih = input("Pilih menu: ")
        
        if pilih == "1":
            tampilkan_buku()
        elif pilih == "2":
            tambah_buku()
        elif pilih == "3":
            pinjam_buku()
        elif pilih == "4":
            print("Terima kasih!")
            break
        else:
            print("Menu tidak valid!")

# Jalankan program
menu()