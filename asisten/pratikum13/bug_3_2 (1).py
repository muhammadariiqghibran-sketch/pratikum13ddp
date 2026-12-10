# Penyebab: __init__ anak menimpa __init__ induk dan super().__init__()
# tidak dipanggil, sehingga nama, harga, _stok, terjual tidak pernah dibuat.
from menu import Menu


class Makanan(Menu):
    def __init__(self, nama, harga, stok, pedas):
        super().__init__(nama, harga, stok)
        self.pedas = pedas


soto = Makanan("Soto Betawi", 18000, 4, 1)
print(soto.pedas)
print(soto)
