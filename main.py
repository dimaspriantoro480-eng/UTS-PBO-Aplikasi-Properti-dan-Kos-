
# Mengimpor class yang dibutuhkan
from properti import Properti
from kamar_kos import KamarKos
from kontrakan import Kontrakan
from penyewa import Penyewa


# List untuk menyimpan data properti dan penyewa
daftar_properti = []
daftar_penyewa = []


# Fungsi untuk menambahkan data properti
def tambah_properti():
    print("\n=== TAMBAH DATA PROPERTI ===")
    print("1. Kamar Kos")
    print("2. Kontrakan")

    pilihan = input("Pilih jenis properti: ")

    if pilihan not in ["1", "2"]:
        print("Pilihan tidak tersedia!")
        return

    id_properti = input("Masukkan ID properti: ")

    # Memeriksa agar ID properti tidak sama
    for properti in daftar_properti:
        if properti.get_id() == id_properti:
            print("ID properti sudah digunakan!")
            return

    alamat = input("Masukkan alamat: ")
    harga = int(input("Masukkan harga sewa: "))

    # Membuat objek berdasarkan jenis properti
    if pilihan == "1":
        nomor = input("Masukkan nomor kamar: ")
        fasilitas = input("Masukkan fasilitas: ")
        kapasitas = int(input("Masukkan kapasitas: "))

        data = KamarKos(
            id_properti, alamat, harga,
            nomor, fasilitas, kapasitas
        )

    else:
        jumlah = int(input("Masukkan jumlah kamar: "))
        luas = float(input("Masukkan luas bangunan: "))
        fasilitas = input("Masukkan fasilitas: ")

        data = Kontrakan(
            id_properti, alamat, harga,
            jumlah, luas, fasilitas
        )

    daftar_properti.append(data)

    print("Data properti berhasil ditambahkan!")


# Fungsi untuk menampilkan seluruh data properti
def tampilkan_properti():
    print("\n=== DAFTAR PROPERTI ===")

    if not daftar_properti:
        print("Belum ada data properti.")
        return

    for properti in daftar_properti:
        print("\n----------------------")
        properti.tampilkan_info()


# Fungsi untuk mencari properti berdasarkan ID
def cari_properti():
    print("\n=== CARI PROPERTI ===")

    id_cari = input("Masukkan ID properti: ")

    for properti in daftar_properti:
        if properti.get_id() == id_cari:
            print("\nData ditemukan!")
            properti.tampilkan_info()
            return

    print("Data properti tidak ditemukan.")


# Fungsi untuk mengubah data properti dan penyewa
def ubah_properti():
    print("\n=== UBAH DATA PROPERTI ===")

    id_cari = input("Masukkan ID properti: ")

    for properti in daftar_properti:
        if properti.get_id() == id_cari:

            print("\nData Properti Ditemukan!")
            properti.tampilkan_info()

            print("\nPilih data yang ingin diubah:")
            print("1. Alamat Properti")
            print("2. Harga Sewa")
            print("3. Status Properti")
            print("4. Nama Penyewa")
            print("5. Nomor HP Penyewa")
            print("6. Kembali")

            pilihan = input("Pilih menu: ")

            # Mengubah alamat properti
            if pilihan == "1":
                alamat = input("Masukkan alamat baru: ")
                properti.set_alamat(alamat)
                print("Alamat berhasil diubah!")

            # Mengubah harga sewa
            elif pilihan == "2":
                harga = int(input("Masukkan harga sewa baru: "))

                if harga <= 0:
                    print("Harga harus lebih dari nol!")
                    return

                properti.set_harga(harga)
                print("Harga sewa berhasil diubah!")

            # Mengubah status properti
            elif pilihan == "3":
                print("\n1. Tersedia")
                print("2. Terisi")

                status = input("Pilih status baru: ")

                if status == "1":
                    properti.set_status("Tersedia")
                    print("Status berhasil diubah!")

                elif status == "2":
                    properti.set_status("Terisi")
                    print("Status berhasil diubah!")

                else:
                    print("Pilihan tidak valid!")

            # Mengubah nama penyewa
            elif pilihan == "4":
                for penyewa in daftar_penyewa:
                    if penyewa.get_properti().get_id() == id_cari:
                        nama = input("Masukkan nama penyewa baru: ")
                        penyewa.set_nama(nama)
                        print("Nama penyewa berhasil diubah!")
                        break
                else:
                    print("Belum ada penyewa pada properti ini.")

            # Mengubah nomor HP penyewa
            elif pilihan == "5":
                for penyewa in daftar_penyewa:
                    if penyewa.get_properti().get_id() == id_cari:
                        no_hp = input("Masukkan nomor HP baru: ")
                        penyewa.set_no_hp(no_hp)
                        print("Nomor HP berhasil diubah!")
                        break
                else:
                    print("Belum ada penyewa pada properti ini.")

            elif pilihan == "6":
                return

            else:
                print("Pilihan tidak valid!")

            return

    print("Data properti tidak ditemukan.")


# Fungsi untuk menambahkan data penyewa
def tambah_penyewa():
    print("\n=== TAMBAH DATA PENYEWA ===")

    properti_tersedia = []

    # Mengambil properti yang masih tersedia
    for properti in daftar_properti:
        if properti.get_status() == "Tersedia":
            properti_tersedia.append(properti)

    if not properti_tersedia:
        print("Tidak ada properti yang tersedia.")
        return

    print("\nDaftar Properti Tersedia:")

    for properti in properti_tersedia:

        if isinstance(properti, KamarKos):
            jenis = "Kamar Kos"

        elif isinstance(properti, Kontrakan):
            jenis = "Kontrakan"

        print(
            properti.get_id(), "-",
            jenis, "-",
            properti.get_alamat(),
            "- Rp", properti.get_harga()
        )

    # Memilih properti yang akan disewa
    id_pilihan = input("\nMasukkan ID properti yang disewa: ")

    properti_dipilih = None

    for properti in properti_tersedia:
        if properti.get_id() == id_pilihan:
            properti_dipilih = properti
            break

    if properti_dipilih is None:
        print("Properti tidak ditemukan.")
        return

    # Memasukkan identitas penyewa
    nama = input("Masukkan nama penyewa: ")
    no_hp = input("Masukkan nomor HP: ")

    # Membuat objek penyewa
    penyewa = Penyewa(nama, no_hp, properti_dipilih)

    daftar_penyewa.append(penyewa)

    # Mengubah status properti menjadi terisi
    properti_dipilih.set_status("Terisi")

    print("Properti berhasil disewa!")
    print("Data penyewa berhasil ditambahkan!")


# Fungsi untuk menampilkan data penyewa
def tampilkan_penyewa():
    print("\n=== DAFTAR PENYEWA ===")

    if not daftar_penyewa:
        print("Belum ada data penyewa.")
        return

    for penyewa in daftar_penyewa:
        print("\n----------------------")
        penyewa.tampilkan_info()


# Fungsi untuk mengecek status properti
def cek_status():
    print("\n=== CEK STATUS PROPERTI ===")
    print("1. Tersedia")
    print("2. Terisi")

    pilihan = input("Pilih status properti: ")

    if pilihan == "1":
        status_dicari = "Tersedia"

    elif pilihan == "2":
        status_dicari = "Terisi"

    else:
        print("Pilihan tidak valid!")
        return

    print(f"\n=== DAFTAR PROPERTI {status_dicari.upper()} ===")

    ditemukan = False

    for properti in daftar_properti:
        if properti.get_status() == status_dicari:
            properti.tampilkan_info()
            print("----------------------")
            ditemukan = True

    if not ditemukan:
        print("Status properti tersebut tidak ada.")


# Fungsi untuk menampilkan menu utama aplikasi
def menu_utama():
    while True:
        print("\n================================")
        print(" SISTEM PENGELOLAAN PROPERTI")
        print("================================")
        print("1. Tambah Data Properti")
        print("2. Tampilkan Data Properti")
        print("3. Cari Data Properti")
        print("4. Ubah Data Properti")
        print("5. Tambah Data Penyewa")
        print("6. Tampilkan Data Penyewa")
        print("7. Cek Status Properti")
        print("8. Keluar")
        print("================================")

        pilihan = input("Masukkan pilihan: ")

        try:
            if pilihan == "1":
                tambah_properti()

            elif pilihan == "2":
                tampilkan_properti()

            elif pilihan == "3":
                cari_properti()

            elif pilihan == "4":
                ubah_properti()

            elif pilihan == "5":
                tambah_penyewa()

            elif pilihan == "6":
                tampilkan_penyewa()

            elif pilihan == "7":
                cek_status()

            elif pilihan == "8":
                print("Terima kasih telah menggunakan aplikasi!")
                break

            else:
                print("Pilihan tidak valid!")

        except ValueError:
            print("Input angka tidak valid!")


# Menjalankan program utama
if __name__ == "__main__":
    menu_utama()
