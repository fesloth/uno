from random import randint
from . import kartu as modul_kartu

nama_pemain = ["Anda", "CPU1", "CPU2"]

# bagian syahla
def game_baru():
    teratas = modul_kartu.kartu_awal()
    giliran = randint(0, 2)
    return {
        "tangan": [modul_kartu.ambil_kartu(7) for i in range(3)],
        "teratas": teratas,
        "warna_aktif": teratas[0],
        "giliran": giliran,
        "pemenang": -1,     # -1 artinya belum ada yang menang
        "catatan": ["Giliran pertama: " + nama_pemain[giliran]],
    }

def ambil_ke_tangan(state, pemain, jumlah):
    tangan = state["tangan"][pemain] + modul_kartu.ambil_kartu(jumlah)
    state["tangan"][pemain] = sorted(tangan)
    state["catatan"].append(nama_pemain[pemain] + " mengambil " + str(jumlah) + " kartu")

def mainkan_kartu(state, pemain, kartu_dimainkan, warna_baru):
    state["tangan"][pemain].remove(kartu_dimainkan)
    state["teratas"] = kartu_dimainkan
    if kartu_dimainkan[0] == "bebas":
        state["warna_aktif"] = warna_baru
    else:
        state["warna_aktif"] = kartu_dimainkan[0]
    state["catatan"].append(nama_pemain[pemain] + " memainkan " + kartu_dimainkan[0] + " " + kartu_dimainkan[1])

    if len(state["tangan"][pemain]) == 0:
        state["pemenang"] = pemain
        return

    state["giliran"] = (pemain + 1) % 3
    if kartu_dimainkan[1] in ("+2", "+4"):
        ambil_ke_tangan(state, state["giliran"], int(kartu_dimainkan[1]))
        state["giliran"] = (state["giliran"] + 1) % 3