#bagian glori
    if state == None:
        return render(request, "game/menu.html")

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
    return render(request, "game/lantai.html", {
        "state": state,
        "tangan": tangan,
        "teratas": modul_kartu.berkas_tengah(state["teratas"], state["warna_aktif"]),
        "warna": modul_kartu.daftar_warna,
        "anda": alur.giliran_anda(state),
        "mulai": "mulai" in request.GET,
        "pilih": pilih if pilih.isdigit() else "",
        "hasil": hasil,
    })