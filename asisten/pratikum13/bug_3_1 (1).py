# Penyebab: Minuman tidak mewarisi Menu (tidak ada "(Menu)"), dan __init__
# tidak memanggil super().__init__, sehingga harga_jual() tidak ditemukan.
from menu import Menu


class Minuman(Menu):
    def __init__(self, nama, harga, stok, dingin):
        super().__init__(nama, harga, stok)
        self.dingin = dingin


es = Minuman("Es Teh", 3000, 5, True)
print(es.nama, es.harga)
print(es.harga_jual())
