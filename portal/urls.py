from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("empresa/", views.empresa, name="empresa"),
    path("productos/", views.productos, name="productos"),
    path("oferta/", views.oferta, name="oferta"),
    path("localizacion/", views.localizacion, name="localizacion"),
    path("contacto/", views.contacto, name="contacto"),
    path("noticias/", views.noticias, name="noticias"),
    path("clima/", views.clima, name="clima"),
    path("clima/api/", views.clima_api, name="clima_api"),
]
