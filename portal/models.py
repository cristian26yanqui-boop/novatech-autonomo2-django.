from django.db import models


class Contacto(models.Model):
    """Tabla Contacto: Nombre, Email, Mensaje (Paso 1)."""
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "Contacto"
        ordering = ["-fecha"]

    def __str__(self):
        return f"{self.nombre} <{self.email}>"
