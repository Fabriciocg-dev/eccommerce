from django.db import models    # Importa el sistema de modelos de Django
from django.utils.text import slugify   # Sirve para crear slugs tipo: "poleras-hombre"

# Create your models here.


# ----------------------------
# MODELO DE CATEGORÍA
# ----------------------------
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)   # Nombre visible de la categoría
    slug = models.SlugField(unique=True)        # Parte de la URL (ej: /poleras-hombre)
    descripcion = models.TextField(blank=True, null=True)
    def __str__(self):
        return self.nombre   # Cómo se muestra en paneles/listas

# ----------------------------
# MODELO DE PRODUCTO
# ----------------------------
class Producto(models.Model):
    nombre = models.CharField(max_length=200)   # Nombre del producto
    descripcion = models.TextField(blank=True)  # Descripción opcional
    precio = models.DecimalField(max_digits=10, decimal_places=2)  # Precio con decimales
    stock = models.PositiveIntegerField()       # Cantidad disponible
    disponible = models.BooleanField(default=True)   # Indica si se vende o está oculto
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    # ↑ Se guarda en: /media/productos/

    categoria = models.ForeignKey(
        Categoria,                   # Relación: un producto tiene UNA categoría
        on_delete=models.CASCADE,    # Si se borra la categoría → se borran productos
        related_name='productos'     # Permite acceder a los productos desde categoría.productos
    )

    creado = models.DateTimeField(auto_now_add=True)     # Guarda fecha cuando se crea
    actualizado = models.DateTimeField(auto_now=True)    # Guarda fecha cada vez que se edita

    def __str__(self):
        return self.nombre
