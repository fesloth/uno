from django.urls import path
from . import views

urlpatterns = [
    path("", views.halaman_game, name="menu"),
    path("lantai/", views.halaman_game, name="lantai"),
]
