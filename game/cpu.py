# Pilihan dan jalannya CPU (CPU acak: memilih kartu cocok secara acak)
from random import choice
from . import kartu as modul_kartu
from . import alur


def pilih_kartu_cpu(tangan, warna_aktif, angka_aktif):
    # Memilih acak satu kartu yang cocok, atau None jika tidak ada
    bisa_dimainkan = [k for k in tangan if modul_kartu.kartu_cocok(k, warna_aktif, angka_aktif)]
    if len(bisa_dimainkan) > 0:
        return choice(bisa_dimainkan)
    return None


def pilih_warna_cpu():
    # Memilih warna acak setelah memainkan kartu Bebas
    return choice(modul_kartu.daftar_warna)


def jalankan_cpu(state):
    # CPU bermain bergantian sampai giliran Anda lagi, atau ada yang menang
    while state["giliran"] != 0 and state["pemenang"] < 0:
        pemain = state["giliran"]
        kartu_dipilih = pilih_kartu_cpu(state["tangan"][pemain], state["warna_aktif"], state["teratas"][1])
        if kartu_dipilih == None:
            alur.ambil_ke_tangan(state, pemain, 1)
            state["giliran"] = (pemain + 1) % 3
        else:
            alur.mainkan_kartu(state, pemain, kartu_dipilih, pilih_warna_cpu())