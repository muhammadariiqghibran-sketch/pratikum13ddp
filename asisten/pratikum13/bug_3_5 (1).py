# Penyebab: str(self) di dalam __str__ memanggil __str__ yang sama terus-menerus
# (rekursi tanpa kasus basis). Gunakan super().__str__() untuk memanggil induk.
from menu import Menu


class Makanan(Menu):
    def __init__(self, nama, harga, stok, pedas):
        super().__init__(nama, harga, stok)
        self.pedas = pedas

    def __str__(self):
        return super().__str__() + " pedas " + str(self.pedas)


nasi = Makanan("Nasi Goreng", 15000, 3, 2)
print(nasi)
