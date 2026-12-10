# Penyebab: typo "harga_juall" membuat method BARU, bukan override.
# Selain itu jenis() belum ditimpa sehingga tertulis "Menu".
from menu import Menu


class Minuman(Menu):
    def __init__(self, nama, harga, stok, dingin):
        super().__init__(nama, harga, stok)
        self.dingin = dingin

    def jenis(self):
        return "Minuman"

    def harga_jual(self):
        if self.dingin:
            return self.harga + 2000
        return self.harga


jus = Minuman("Jus Alpukat", 8000, 5, True)
print(jus)
print("Bayar 2 gelas:", jus.harga_jual() * 2)
