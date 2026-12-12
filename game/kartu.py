# Aturan kartu. Satu kartu = [warna, angka].
# Deck TIDAK TERBATAS: setiap ambil kartu, pilih acak dari daftar semua jenis kartu.
from random import choice, randint

daftar_warna = ["merah", "kuning", "hijau", "biru"]
semua_kartu = ([[warna, str(angka)] for warna in daftar_warna for angka in range(10)]
               + [[warna, "+2"] for warna in daftar_warna]
               + [["bebas", "+4"], ["bebas", "Ganti Warna"]] * 4)
nama_file_angka = {"+2": "tambah2", "+4": "tambah4", "Ganti Warna": "ganti"}


def ambil_kartu(jumlah):
    # Mengambil beberapa kartu baru, hasilnya diurutkan
    return sorted(list(choice(semua_kartu)) for i in range(jumlah))


def kartu_awal():
    # Kartu pertama di meja: selalu kartu angka
    return [choice(daftar_warna), str(randint(0, 9))]


def kartu_cocok(kartu, warna_aktif, angka_aktif):
    # Bisa dimainkan kalau warna sama, angka sama, atau kartu Bebas
    return kartu[0] in (warna_aktif, "bebas") or kartu[1] == angka_aktif


def nama_berkas(kartu):
    # Nama file gambar di asset/kartu/, contoh: merah_5, merah_tambah2, bebas_ganti
    return kartu[0] + "_" + nama_file_angka.get(kartu[1], kartu[1])


def berkas_tengah(kartu, warna_aktif):
    # Kartu di tengah meja. Kartu Bebas tampil sebagai kartu warna polos sesuai warna yang dipilih
    # (file asset/kartu/merah.png, kuning.png, hijau.png, biru.png)
    if kartu[0] == "bebas":
        return warna_aktif
    return nama_berkas(kartu)