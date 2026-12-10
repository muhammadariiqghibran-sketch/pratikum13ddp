"""Kantin Digital 2.0 - program utama Praktikum 13."""
import random
from menu import rupiah
from jenis_menu import Makanan, Minuman

# ===== Isi dengan data Anda =====
NIM = "0110226030"
NAMA_PANGGILAN = "Ariiq"
# ================================

A = int(NIM[-1]) if NIM[-1] != "0" else 10
B = int(NIM[-2:]) if int(NIM[-2:]) >= 10 else int(NIM[-2:]) + 10
SEED = int(NIM)


def siapkan(seed):
    """Enam menu dengan stok acak 3-8."""
    random.seed(seed)
    return [
        Makanan("Nasi Goreng", 15000, random.randint(3, 8), 2),
        Makanan("Mie Ayam", 13000, random.randint(3, 8), 1),
        Makanan("Gado-gado", 12000, random.randint(3, 8), 0),
        Minuman("Es Teh", 3000, random.randint(3, 8), True),
        Minuman("Teh Hangat", 3000, random.randint(3, 8), False),
        Minuman("Jus Alpukat", 8000, random.randint(3, 8), True),
    ]


def jualan(daftar, kali):
    """Sejumlah transaksi acak: satu menu, 1-3 porsi."""
    pendapatan = 0
    ditolak = 0
    for _ in range(kali):
        menu = random.choice(daftar)
        jumlah = random.randint(1, 3)
        if menu.kurangi_stok(jumlah):
            pendapatan += menu.harga_jual() * jumlah
        else:
            ditolak += 1
    return pendapatan, ditolak


def main():
    daftar = siapkan(SEED)
    print("=== MENU HARI INI ===")
    for menu in daftar:
        print(menu)

    pendapatan, ditolak = jualan(daftar, 10 + A)

    porsi_makanan = 0
    porsi_minuman = 0
    for menu in daftar:
        if isinstance(menu, Makanan):
            porsi_makanan += menu.terjual
        elif isinstance(menu, Minuman):
            porsi_minuman += menu.terjual

    print("\n=== LAPORAN UNTUK", NAMA_PANGGILAN, "===")
    print("Transaksi     :", 10 + A, "(ditolak", ditolak, ")")
    print("Pendapatan    :", rupiah(pendapatan))
    print("Porsi makanan :", porsi_makanan)
    print("Porsi minuman :", porsi_minuman)

    print("\n=== SISA STOK ===")
    for menu in daftar:
        print(menu)


if __name__ == "__main__":
    main()
