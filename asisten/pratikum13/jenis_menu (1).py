"""Class anak dari Menu: Makanan dan Minuman."""
from menu import Menu


class Makanan(Menu):
    def __init__(self, nama, harga, stok, pedas):
        super().__init__(nama, harga, stok)
        self.pedas = pedas

    def jenis(self):
        return "Makanan"

    def __str__(self):
        return super().__str__() + " pedas " + str(self.pedas)


class Minuman(Menu):
    TAMBAHAN_ES = 2000

    def __init__(self, nama, harga, stok, dingin):
        super().__init__(nama, harga, stok)
        self.dingin = dingin

    def jenis(self):
        return "Minuman"

    def harga_jual(self):
        if self.dingin:
            return super().harga_jual() + self.TAMBAHAN_ES
        return super().harga_jual()


if __name__ == "__main__":
    mk = Makanan("Soto Betawi", 18000, 4, 1)
    mn = Minuman("Es Teh", 3000, 5, True)
    mh = Minuman("Teh Hangat", 3000, 5, False)
    print(mk)
    print(mn, "| harga_jual:", mn.harga_jual())   # 5000
    print(mh, "| harga_jual:", mh.harga_jual())   # 3000
