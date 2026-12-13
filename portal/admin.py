from django.contrib import admin
from .models import Contacto, Noticia, OfertaMes, Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("sku", "nombre", "categoria", "precio", "stock")
    search_fields = ("sku", "nombre", "categoria")


@admin.register(OfertaMes)
class OfertaMesAdmin(admin.ModelAdmin):
    list_display = ("producto", "porcentaje_descuento", "precio_oferta", "mes_vigencia", "activo")
    list_filter = ("activo", "mes_vigencia")


@admin.register(Noticia)
class NoticiaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "fecha")
    search_fields = ("titulo", "contenido")


@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "fecha")
    search_fields = ("nombre", "email")
