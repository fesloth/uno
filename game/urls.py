from django.urls import path
from . import views

urlpatterns = [
    path("", views.menu, name="menu"),
    path("lantai/", views.lantai, name="lantai"),
]