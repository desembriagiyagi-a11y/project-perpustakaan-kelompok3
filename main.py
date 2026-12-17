import buku
import riwayat
import undo
import antrean


def tampilkan_menu():
    print("\n" + "=" * 48)
    print("       SISTEM PERPUSTAKAAN MINI (TEMA 3)")
    print("=" * 48)
    print("--- Koleksi Buku (Tahap 1) ---")
    print(" 1. Tambah buku")
    print(" 2. Tampilkan semua buku")
    print(" 3. Cari buku")
    print(" 4. Update status buku (Pinjam / Kembalikan)")
    print(" 5. Filter buku")
    print(" 6. Hapus buku")
    print("--- Riwayat Peminjaman (Tahap 2) ---")
    print(" 7. Tampilkan seluruh riwayat")
    print(" 8. Tampilkan riwayat per buku")
    print(" 9. Tampilkan riwayat terbaru")
    print("--- Undo Aksi (Tahap 3) ---")
    print("10. Undo aksi terakhir")
    print("11. Lihat aksi terakhir")
    print("--- Antrean Pemesanan (Tahap 4) ---")
    print("12. Pesan buku (Masuk antrean)")
    print("13. Layani pemesan (Pinjamkan dari antrean)")
    print("14. Lihat antrean pemesanan")
    print("-" * 48)
    print(" 0. Keluar")
    print("=" * 48)


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-14): ").strip()
        print()

        if pilihan == "1":
            buku.tambah_buku()
        elif pilihan == "2":
            buku.tampilkan_semua_buku()
        elif pilihan == "3":
            buku.cari_buku()
        elif pilihan == "4":
            buku.update_status_buku()
        elif pilihan == "5":
            buku.filter_buku()
        elif pilihan == "6":
            buku.hapus_buku()
        elif pilihan == "7":
            riwayat.tampilkan_semua_riwayat()
        elif pilihan == "8":
            riwayat.tampilkan_riwayat_buku()
        elif pilihan == "9":
            riwayat.tampilkan_riwayat_terbaru()
        elif pilihan == "10":
            undo.undo_terakhir(
                buku.daftar_buku,
                buku.cari_buku_by_kode,
                buku.hapus_buku_inti,
                buku.ubah_status_inti,
                buku.sisipkan_buku_inti,
            )
        elif pilihan == "11":
            undo.lihat_aksi_terakhir()
        elif pilihan == "12":
            antrean.pesan_buku(buku.daftar_buku, buku.cari_buku_by_kode)
        elif pilihan == "13":
            antrean.layani_pemesan(
                buku.daftar_buku,
                buku.cari_buku_by_kode,
                buku.ubah_status_inti,
            )
        elif pilihan == "14":
            antrean.lihat_antrean(buku.daftar_buku, buku.cari_buku_by_kode)
        elif pilihan == "0":
            print("Terima kasih telah menggunakan Sistem Perpustakaan Mini.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih angka 0 sampai 14.")


if __name__ == "__main__":
    main()