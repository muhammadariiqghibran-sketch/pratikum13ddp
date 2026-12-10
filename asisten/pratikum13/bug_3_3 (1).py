# Penyebab: super() sudah mengirim self otomatis; menulis self lagi
# membuat argumen berlebih (self otomatis + self + nama + harga + stok = 5).
from menu import Menu


class Makanan(Menu):
    def __init__(self, nama, harga, stok, pedas):
        super().__init__(nama, harga, stok)
        self.pedas = pedas


mie = Makanan("Mie Ayam", 13000, 5, 1)
print(mie)
