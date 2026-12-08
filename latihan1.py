"""
Aplikasi Daftar Tugas (To-Do List) sederhana
Fitur:
1. Menambahkan tugas baru
2. Menampilkan daftar tugas
3. Menandai tugas yang sudah selesai
4. Memvalidasi input agar judul tugas tidak kosong
"""

daftar_tugas = []  # setiap tugas: {"judul": str, "selesai": bool}


def tambah_tugas(judul):
    """Fitur 1 + 4: tambah tugas, tolak jika judul kosong."""
    judul = judul.strip()
    if not judul:  # validasi input
        print("Gagal: judul tugas tidak boleh kosong!")
        return False
    daftar_tugas.append({"judul": judul, "selesai": False})
    print(f"Tugas '{judul}' berhasil ditambahkan.")
    return True


def tampilkan_tugas():
    """Fitur 2: tampilkan semua tugas beserta statusnya."""
    if not daftar_tugas:
        print("Belum ada tugas.")
        return
    print("\n=== DAFTAR TUGAS ===")
    for i, tugas in enumerate(daftar_tugas, start=1):
        status = "[x]" if tugas["selesai"] else "[ ]"
        print(f"{i}. {status} {tugas['judul']}")
    print()


def tandai_selesai(nomor):
    """Fitur 3: tandai tugas sebagai selesai berdasarkan nomor."""
    if 1 <= nomor <= len(daftar_tugas):
        daftar_tugas[nomor - 1]["selesai"] = True
        print(f"Tugas '{daftar_tugas[nomor - 1]['judul']}' ditandai selesai.")
    else:
        print("Nomor tugas tidak valid.")


def menu():
    while True:
        print("\n--- MENU ---")
        print("1. Tambah tugas")
        print("2. Lihat daftar tugas")
        print("3. Tandai tugas selesai")
        print("4. Keluar")
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            tambah_tugas(input("Judul tugas: "))
        elif pilihan == "2":
            tampilkan_tugas()
        elif pilihan == "3":
            tampilkan_tugas()
            try:
                tandai_selesai(int(input("Nomor tugas yang selesai: ")))
            except ValueError:
                print("Masukkan angka yang valid.")
        elif pilihan == "4":
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak tersedia.")


if __name__ == "__main__":
    menu()
