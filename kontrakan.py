
# Mengimpor class Properti sebagai class induk
from properti import Properti


# Class Kontrakan merupakan turunan dari Properti
class Kontrakan(Properti):

    # Constructor untuk menginisialisasi data kontrakan
    def __init__(self, id_properti, alamat, harga_sewa,
                 jumlah_kamar, luas_bangunan, fasilitas):

        # Memanggil constructor class Properti
        super().__init__(id_properti, alamat, harga_sewa)

        # Atribut khusus kontrakan
        self.__jumlah_kamar = jumlah_kamar
        self.__luas_bangunan = luas_bangunan
        self.__fasilitas = fasilitas

    # Getter untuk mengambil jumlah kamar
    def get_jumlah_kamar(self):
        return self.__jumlah_kamar

    # Getter untuk mengambil luas bangunan
    def get_luas_bangunan(self):
        return self.__luas_bangunan

    # Method untuk menampilkan informasi kontrakan
    def tampilkan_info(self):
        super().tampilkan_info()

        print("Jumlah Kamar :", self.__jumlah_kamar)
        print("Luas Bangunan:", self.__luas_bangunan, "m2")
        print("Fasilitas    :", self.__fasilitas)

    # Method untuk mengecek informasi kondisi kontrakan
    def cek_kondisi(self):
        return "Kontrakan memiliki " + str(self.__jumlah_kamar) + " kamar"
