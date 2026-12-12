# bagian syahla
from django.shortcuts import render, redirect
from . import alur, cpu
from . import kartu as modul_kartu

def menu(request):
    return render(request, "views/menu.html")

def lantai(request):
    return render(request, "views/lantai.html")

def halaman_game(request):
    state = request.session.get("uno")
    aksi = request.GET.get("a")

    if aksi == "baru":
        state = alur.game_baru()
    elif aksi == "keluar":
        state = None
    elif state != None and aksi == "ambil":
        alur.aksi_ambil(state)
    elif state != None and aksi == "main":
        nomor = request.GET.get("i", "")
        alur.aksi_main(state, int(nomor) if nomor.isdigit() else -1, request.GET.get("w"))

    if state != None:
        cpu.jalankan_cpu(state)

    if aksi != None:   
        request.session["uno"] = state
        return redirect("/?mulai" if aksi == "baru" else "/")

#bagian glori
    if state == None:
        return render(request, "views/menu.html")

    # Data untuk tampilan lantai
    tangan = []
    for nomor, kartu in enumerate(state["tangan"][0]):
        cocok = modul_kartu.kartu_cocok(kartu, state["warna_aktif"], state["teratas"][1])
        tangan.append((nomor, kartu, cocok, modul_kartu.nama_berkas(kartu)))
    if state["pemenang"] == 0:
        hasil = ("menang", "😄", "Anda Menang!")
    else:
        hasil = ("kalah", "😢", "Anda Kalah")
    pilih = request.GET.get("pilih", "")    # nomor kartu Bebas yang sedang dipilih warnanya
    return render(request, "views/lantai.html", {
        "state": state,
        "tangan": tangan,
        "teratas": modul_kartu.berkas_tengah(state["teratas"], state["warna_aktif"]),
        "warna": modul_kartu.daftar_warna,
        "anda": alur.giliran_anda(state),
        "mulai": "mulai" in request.GET,
        "pilih": pilih if pilih.isdigit() else "",
        "hasil": hasil,
    })