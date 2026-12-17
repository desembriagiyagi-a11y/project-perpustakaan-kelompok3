# Modul Riwayat Peminjaman - Doubly Linked List (R1-R4)
from datetime import datetime


class Node:
    """Node untuk Doubly Linked List riwayat."""

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    """Doubly Linked List dengan pointer head dan tail."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def insert_akhir(self, data):
        """Menambah catatan baru di belakang dalam O(1) menggunakan tail."""
        node_baru = Node(data)
        if self.is_empty():
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            node_baru.prev = self.tail
            self.tail = node_baru
        self._size += 1


# Penampung global riwayat dan counter nomor urut otomatis
daftar_riwayat = DoublyLinkedList()
_counter_no_urut = 0


def _format_aksi(data):
    """Menampilkan 'UNDO (AKSI)' untuk aksi UNDO, atau nama aksi biasa."""
    if data["aksi"] == "UNDO":
        return f"UNDO ({data['aksi_dibatalkan']})"
    return data["aksi"]


def _cetak_header_tabel():
    garis = "-" * 116
    print(garis)
    print(
        f"{'No':<4} {'Waktu':<19} {'Aksi':<16} {'Kode':<8} "
        f"{'Judul Buku':<25} {'Nilai Lama':<18} {'Nilai Baru':<18}"
    )
    print(garis)


def _cetak_baris_riwayat(data):
    judul_tampil = data["judul"][:23] + ".." if len(data["judul"]) > 25 else data["judul"]
    lama_tampil = data["nilai_lama"][:16] + ".." if len(data["nilai_lama"]) > 18 else data["nilai_lama"]
    baru_tampil = data["nilai_baru"][:16] + ".." if len(data["nilai_baru"]) > 18 else data["nilai_baru"]
    print(
        f"{data['no_urut']:<4} {data['waktu']:<19} {_format_aksi(data):<16} "
        f"{data['kode_buku']:<8} {judul_tampil:<25} {lama_tampil:<18} {baru_tampil:<18}"
    )


def catat_riwayat(aksi, kode_buku, judul, nilai_lama, nilai_baru, aksi_dibatalkan="-", keterangan="-"):
    """Fitur R1: Mencatat satu aksi ke akhir Doubly Linked List."""
    global _counter_no_urut
    _counter_no_urut += 1

    catatan = {
        "no_urut": _counter_no_urut,
        "aksi": aksi,
        "kode_buku": kode_buku,
        "judul": judul,
        "nilai_lama": nilai_lama,
        "nilai_baru": nilai_baru,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "aksi_dibatalkan": aksi_dibatalkan,
        "keterangan": keterangan,
    }
    daftar_riwayat.insert_akhir(catatan)


def tampilkan_semua_riwayat():
    """Fitur R2: Menampilkan seluruh riwayat dari paling lama ke paling baru."""
    if daftar_riwayat.is_empty():
        print("Belum ada riwayat.")
        return

    hitung = {
        "TAMBAH": 0,
        "PINJAM": 0,
        "KEMBALI": 0,
        "HAPUS": 0,
        "UNDO": 0,
        "PINJAM_ANTREAN": 0,
    }
    total = 0

    _cetak_header_tabel()
    curr = daftar_riwayat.head
    while curr is not None:
        data = curr.data
        _cetak_baris_riwayat(data)
        if data["aksi"] in hitung:
            hitung[data["aksi"]] += 1
        total += 1
        curr = curr.next

    print("-" * 116)
    print(
        f"Ringkasan: TAMBAH {hitung['TAMBAH']} | PINJAM {hitung['PINJAM']} | "
        f"KEMBALI {hitung['KEMBALI']} | HAPUS {hitung['HAPUS']} | "
        f"UNDO {hitung['UNDO']} | PINJAM_ANTREAN {hitung['PINJAM_ANTREAN']} | Total {total}"
    )


def tampilkan_riwayat_buku():
    """Fitur R3: Menampilkan riwayat berdasarkan kode buku (exact match)."""
    kode_cari = input("Masukkan kode buku yang dicari riwayatnya: ").strip()
    if not kode_cari:
        print("Kode buku tidak boleh kosong.")
        return

    jumlah = 0
    curr = daftar_riwayat.head
    while curr is not None:
        if curr.data["kode_buku"] == kode_cari:
            if jumlah == 0:
                _cetak_header_tabel()
            _cetak_baris_riwayat(curr.data)
            jumlah += 1
        curr = curr.next

    if jumlah == 0:
        print(f"Tidak ada riwayat untuk buku dengan kode '{kode_cari}'.")
    else:
        print("-" * 116)
        print(f"Menampilkan {jumlah} riwayat untuk buku {kode_cari}.")


def tampilkan_riwayat_terbaru():
    """Fitur R4: Menampilkan N riwayat terbaru dari tail ke head."""
    if daftar_riwayat.is_empty():
        print("Belum ada riwayat.")
        return

    n_input = input("Masukkan jumlah riwayat terbaru yang ingin ditampilkan (N): ").strip()
    try:
        n = int(n_input)
        if n <= 0:
            print("Jumlah N harus berupa angka bulat lebih dari 0.")
            return
    except ValueError:
        print("Input tidak valid. Masukkan angka bulat lebih dari 0.")
        return

    jumlah = 0
    _cetak_header_tabel()
    curr = daftar_riwayat.tail
    while curr is not None and jumlah < n:
        _cetak_baris_riwayat(curr.data)
        jumlah += 1
        curr = curr.prev

    print("-" * 116)
    print(f"Menampilkan {jumlah} riwayat terbaru.")
