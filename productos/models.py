from django.db import models
from django.urls import reverse

class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()

    def __str__(self):
        return self.nombre

    # Esto ayuda a las Vistas Genéricas a saber a dónde ir tras crear/editar
    def get_absolute_url(self):
        return reverse('producto_list')