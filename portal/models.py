from django.db import models


class Producto(models.Model):
    """Tabla Producto cargada dinámicamente desde la base de datos."""
    sku = models.CharField(max_length=30, unique=True)
    categoria = models.CharField(max_length=60)
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    imagen = models.ImageField(upload_to="productos/", blank=True, null=True)

    class Meta:
        db_table = "Producto"
        ordering = ["id"]

    def __str__(self):
        return f"{self.nombre} ({self.sku})"


class OfertaMes(models.Model):
    """Tabla OfertaMes relacionada con Producto, visualizada desde la BD."""
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name="ofertas")
    porcentaje_descuento = models.PositiveIntegerField(default=15)
    precio_oferta = models.DecimalField(max_digits=10, decimal_places=2)
    cualidades = models.TextField()
    mes_vigencia = models.CharField(max_length=40, default="Diciembre 2026")
    imagen = models.ImageField(upload_to="ofertas/", blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = "OfertaMes"
        ordering = ["-id"]
        verbose_name = "Oferta del Mes"
        verbose_name_plural = "Ofertas del Mes"

    def __str__(self):
        return f"Oferta {self.porcentaje_descuento}% - {self.producto.nombre}"


class Noticia(models.Model):
    """Tabla Noticia con fecha, título, contenido e imagen (Instrucción 10)."""
    fecha = models.DateField()
    titulo = models.CharField(max_length=150)
    contenido = models.TextField()
    imagen = models.ImageField(upload_to="noticias/", blank=True, null=True)

    class Meta:
        db_table = "Noticia"
        ordering = ["-fecha", "-id"]

    def __str__(self):
        return f"{self.titulo} ({self.fecha})"


class Contacto(models.Model):
    """Tabla Contacto: Nombre, Email, Mensaje."""
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "Contacto"
        ordering = ["-fecha"]

    def __str__(self):
        return f"{self.nombre} <{self.email}>"
