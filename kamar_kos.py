
# Mengimpor class Properti sebagai class induk
from properti import Properti


# Class KamarKos merupakan turunan dari Properti
class KamarKos(Properti):

    # Constructor untuk menginisialisasi data kamar kos
    def __init__(self, id_properti, alamat, harga_sewa,
                 nomor_kamar, fasilitas, kapasitas):

        # Memanggil constructor class Properti
        super().__init__(id_properti, alamat, harga_sewa)

        # Atribut khusus kamar kos
        self.__nomor_kamar = nomor_kamar
        self.__fasilitas = fasilitas
        self.__kapasitas = kapasitas

    # Getter untuk mengambil nomor kamar
    def get_nomor_kamar(self):
        return self.__nomor_kamar

    # Getter untuk mengambil fasilitas kamar
    def get_fasilitas(self):
        return self.__fasilitas

    # Method untuk menampilkan informasi kamar kos
    def tampilkan_info(self):
        super().tampilkan_info()

        print("Nomor Kamar :", self.__nomor_kamar)
        print("Fasilitas   :", self.__fasilitas)
        print("Kapasitas   :", self.__kapasitas, "orang")

    # Method untuk mengecek kapasitas kamar
    def cek_kapasitas(self):
        return self.__kapasitas
