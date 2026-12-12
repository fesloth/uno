from django.shortcuts import render

def menu(request):
    return render(request, "menu.html")
def menu(request):
    return render(request, "views/menu.html")
def lantai(request):
    return render(request, "views/lantai.html")