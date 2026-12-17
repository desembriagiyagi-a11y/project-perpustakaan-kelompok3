from riwayat import catat_riwayat
from undo import rekam_undo
from antrean import jumlah_pemesan, bisa_dipinjam_langsung

# Koleksi utama buku di memori
daftar_buku = []


# ==========================================
# FUNGSI INTI (tidak mencatat riwayat / undo)
# ==========================================

def cari_buku_by_kode(koleksi, kode_buku):
    """Mencari buku berdasarkan kode persis (exact match). Mengembalikan (indeks, buku)."""
    for idx, buku in enumerate(koleksi):
        if buku["kode_buku"] == kode_buku:
            return idx, buku
    return -1, None


def tambah_buku_inti(koleksi, buku_baru):
    koleksi.append(buku_baru)


def sisipkan_buku_inti(koleksi, data_buku, posisi):
    if posisi < 0:
        posisi = 0
    elif posisi > len(koleksi):
        posisi = len(koleksi)
    koleksi.insert(posisi, data_buku)


def ubah_status_inti(buku, status_baru):
    buku["status"] = status_baru


def hapus_buku_inti(koleksi, kode_buku):
    idx, _ = cari_buku_by_kode(koleksi, kode_buku)
    if idx != -1:
        return koleksi.pop(idx)
    return None


# ==========================================
# HELPER TAMPILAN & KONFIRMASI
# ==========================================

def _cetak_tabel_buku(data_list):
    garis = "-" * 102
    print(garis)
    print(
        f"{'Kode':<8} {'Judul':<28} {'Pengarang':<22} "
        f"{'Genre':<15} {'Tahun':<7} {'Status':<10}"
    )
    print(garis)
    for b in data_list:
        judul = b["judul"][:26] + ".." if len(b["judul"]) > 28 else b["judul"]
        pengarang = b["pengarang"][:20] + ".." if len(b["pengarang"]) > 22 else b["pengarang"]
        genre = b["genre"][:13] + ".." if len(b["genre"]) > 15 else b["genre"]
        print(
            f"{b['kode_buku']:<8} {judul:<28} {pengarang:<22} "
            f"{genre:<15} {b['tahun_terbit']:<7} {b['status']:<10}"
        )
    print(garis)


def _konfirmasi(pesan):
    while True:
        jawab = input(f"{pesan} (y/n): ").strip().lower()
        if jawab in ("y", "n"):
            return jawab == "y"
        print("Masukkan 'y' atau 'n'.")


# ==========================================
# FITUR TAHAP 1 (F1 - F6)
# ==========================================

def tambah_buku():
    """Fitur F1: Menambah buku baru ke koleksi (+ R1 & U2)."""
    kode = input("Kode buku (mis. BK001): ").strip()
    if not kode:
        print("Kode buku tidak boleh kosong.")
        return
    if cari_buku_by_kode(daftar_buku, kode)[1] is not None:
        print(f"Kode buku '{kode}' sudah digunakan.")
        return

    judul = input("Judul buku: ").strip()
    if not judul:
        print("Judul buku tidak boleh kosong.")
        return

    pengarang = input("Pengarang: ").strip()
    if not pengarang:
        print("Pengarang tidak boleh kosong.")
        return

    genre = input("Genre: ").strip()
    if not genre:
        print("Genre tidak boleh kosong.")
        return

    tahun_str = input("Tahun terbit: ").strip()
    try:
        tahun = int(tahun_str)
        if tahun <= 0:
            print("Tahun terbit harus berupa angka positif.")
            return
    except ValueError:
        print("Tahun terbit harus berupa angka bulat.")
        return

    buku_baru = {
        "kode_buku": kode,
        "judul": judul,
        "pengarang": pengarang,
        "genre": genre,
        "tahun_terbit": tahun,
        "status": "Tersedia",
    }

    tambah_buku_inti(daftar_buku, buku_baru)
    ringkasan = f"{genre}; {tahun}"
    catat_riwayat("TAMBAH", kode, judul, "-", ringkasan)
    rekam_undo("TAMBAH", kode, "-")
    print(f"Buku '{judul}' ({kode}) berhasil ditambahkan.")


def tampilkan_semua_buku():
    """Fitur F2: Menampilkan seluruh koleksi buku."""
    if not daftar_buku:
        print("Koleksi buku masih kosong.")
        return
    _cetak_tabel_buku(daftar_buku)
    print(f"Total buku: {len(daftar_buku)}")


def cari_buku():
    """Fitur F3: Mencari buku berdasarkan kode buku (exact match)."""
    kode = input("Masukkan kode buku yang dicari: ").strip()
    if not kode:
        print("Kode buku tidak boleh kosong.")
        return

    _, buku = cari_buku_by_kode(daftar_buku, kode)
    if buku is None:
        print(f"Buku dengan kode '{kode}' tidak ditemukan.")
        return

    _cetak_tabel_buku([buku])


def update_status_buku():
    """Fitur F4: Mengubah status buku Pinjam/Kembali (+ R1, U2, & Q2)."""
    kode = input("Masukkan kode buku yang akan diubah statusnya: ").strip()
    if not kode:
        print("Kode buku tidak boleh kosong.")
        return

    _, buku = cari_buku_by_kode(daftar_buku, kode)
    if buku is None:
        print(f"Buku dengan kode '{kode}' tidak ditemukan.")
        return

    status_lama = buku["status"]

    if status_lama == "Tersedia":
        # Q2: Periksa antrean sebelum menampilkan konfirmasi pinjam
        if not bisa_dipinjam_langsung(buku):
            n = jumlah_pemesan(kode)
            print(
                f"Buku '{buku['judul']}' tidak dapat dipinjam langsung karena memiliki "
                f"{n} pemesan di antrean. Gunakan menu Layani pemesan."
            )
            return

        if not _konfirmasi(f"Pinjam buku '{buku['judul']}' (Tersedia -> Dipinjam)?"):
            print("Perubahan status dibatalkan.")
            return

        ubah_status_inti(buku, "Dipinjam")
        catat_riwayat("PINJAM", kode, buku["judul"], "Tersedia", "Dipinjam")
        rekam_undo("PINJAM", kode, "Tersedia")
        print(f"Buku '{buku['judul']}' berhasil dipinjam. Status: Dipinjam.")

    else:  # status_lama == "Dipinjam"
        if not _konfirmasi(f"Kembalikan buku '{buku['judul']}' (Dipinjam -> Tersedia)?"):
            print("Perubahan status dibatalkan.")
            return

        ubah_status_inti(buku, "Tersedia")
        catat_riwayat("KEMBALI", kode, buku["judul"], "Dipinjam", "Tersedia")
        rekam_undo("KEMBALI", kode, "Dipinjam")
        print(f"Buku '{buku['judul']}' berhasil dikembalikan. Status: Tersedia.")

        # Q2: Pesan tambahan jika buku yang baru dikembalikan punya pemesan
        n = jumlah_pemesan(kode)
        if n > 0:
            print(
                f"Buku '{buku['judul']}' memiliki {n} pemesan di antrean. "
                f"Gunakan menu Layani pemesan."
            )


def filter_buku():
    """Fitur F5: Menyaring buku berdasarkan status atau genre."""
    if not daftar_buku:
        print("Koleksi buku masih kosong.")
        return

    print("Filter berdasarkan:")
    print("1. Status (Tersedia / Dipinjam)")
    print("2. Genre")
    pilihan = input("Pilih opsi (1/2): ").strip()

    if pilihan == "1":
        status = input("Masukkan status (Tersedia/Dipinjam): ").strip().capitalize()
        if status not in ("Tersedia", "Dipinjam"):
            print("Status tidak valid. Pilih 'Tersedia' atau 'Dipinjam'.")
            return
        hasil = [b for b in daftar_buku if b["status"] == status]
    elif pilihan == "2":
        genre = input("Masukkan genre: ").strip().lower()
        if not genre:
            print("Genre tidak boleh kosong.")
            return
        hasil = [b for b in daftar_buku if b["genre"].lower() == genre]
    else:
        print("Pilihan tidak valid.")
        return

    if not hasil:
        print("Tidak ada buku yang sesuai dengan kriteria filter.")
    else:
        _cetak_tabel_buku(hasil)
        print(f"Ditemukan {len(hasil)} buku.")


def hapus_buku():
    """Fitur F6: Menghapus buku dari koleksi (+ R1, U2, & Q2)."""
    kode = input("Masukkan kode buku yang akan dihapus: ").strip()
    if not kode:
        print("Kode buku tidak boleh kosong.")
        return

    idx, buku = cari_buku_by_kode(daftar_buku, kode)
    if buku is None:
        print(f"Buku dengan kode '{kode}' tidak ditemukan.")
        return

    if buku["status"] == "Dipinjam":
        print(f"Buku '{buku['judul']}' sedang Dipinjam dan tidak dapat dihapus.")
        return

    # Q2: Periksa antrean sebelum konfirmasi hapus
    n = jumlah_pemesan(kode)
    if n > 0:
        print(
            f"Buku '{buku['judul']}' tidak dapat dihapus karena masih memiliki "
            f"{n} pemesan di antrean. Layani atau keluarkan pemesan terlebih dahulu."
        )
        return

    if not _konfirmasi(f"Yakin ingin menghapus buku '{buku['judul']}' ({kode})?"):
        print("Penghapusan dibatalkan.")
        return

    salinan_buku = buku.copy()
    ringkasan = f"{salinan_buku['genre']}; {salinan_buku['tahun_terbit']}"
    hapus_buku_inti(daftar_buku, kode)
    catat_riwayat("HAPUS", kode, salinan_buku["judul"], ringkasan, "-")
    rekam_undo("HAPUS", kode, salinan_buku, posisi=idx)
    print(f"Buku '{salinan_buku['judul']}' ({kode}) berhasil dihapus.")