
# Class induk untuk semua jenis properti
class Properti:

    # Constructor untuk menginisialisasi data properti
    def __init__(self, id_properti, alamat, harga_sewa):
        self.__id_properti = id_properti
        self.__alamat = alamat
        self.__harga_sewa = harga_sewa
        self.__status = "Tersedia"

    # Getter untuk mengambil ID properti
    def get_id(self):
        return self.__id_properti

    # Getter untuk mengambil alamat properti
    def get_alamat(self):
        return self.__alamat

    # Getter untuk mengambil harga sewa
    def get_harga(self):
        return self.__harga_sewa

    # Getter untuk mengambil status properti
    def get_status(self):
        return self.__status

    # Setter untuk mengubah status properti
    def set_status(self, status):
        self.__status = status

    # Setter untuk mengubah alamat properti
    def set_alamat(self, alamat):
        self.__alamat = alamat

    # Setter untuk mengubah harga sewa
    def set_harga(self, harga):
        self.__harga_sewa = harga

    # Method untuk menampilkan informasi properti
    def tampilkan_info(self):
        print("ID Properti :", self.__id_properti)
        print("Alamat      :", self.__alamat)
        print("Harga Sewa  : Rp", self.__harga_sewa)
        print("Status      :", self.__status)
