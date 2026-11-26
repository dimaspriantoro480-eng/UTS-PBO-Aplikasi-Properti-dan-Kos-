
# Class untuk menyimpan data penyewa
class Penyewa:

    # Constructor untuk menginisialisasi data penyewa
    def __init__(self, nama, no_hp, properti):
        self.__nama = nama
        self.__no_hp = no_hp
        self.__properti = properti

    # Setter untuk mengubah nama penyewa
    def set_nama(self, nama):
        self.__nama = nama

    # Setter untuk mengubah nomor HP penyewa
    def set_no_hp(self, no_hp):
        self.__no_hp = no_hp

    # Getter untuk mengambil objek properti
    def get_properti(self):
        return self.__properti

    # Getter untuk mengambil nama penyewa
    def get_nama(self):
        return self.__nama

    # Getter untuk mengambil nomor HP penyewa
    def get_no_hp(self):
        return self.__no_hp

    # Method untuk menampilkan informasi penyewa
    def tampilkan_info(self):
        print("Nama Penyewa :", self.__nama)
        print("Nomor HP     :", self.__no_hp)
        print("Properti yang Disewa:")

        self.__properti.tampilkan_info()

    # Method untuk mengecek ID tempat tinggal penyewa
    def cek_tempat_tinggal(self):
        return self.__properti.get_id()
