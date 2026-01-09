from django.shortcuts import render, get_object_or_404 # render = muestra plantillas HTML
# get_object_or_404 = busca un objeto o muestra error 404 si no existe

from .models import Categoria, Producto # Importamos los modelos para consultar en la base de datos

# LISTA TODAS LAS CATEGORÍAS
def lista_categorias(request):
    categorias = Categoria.objects.all()  # Obtiene todas las categorías desde la base de datos
    return render(request, 'tienda/categorias.html', {'categorias': categorias}) #Renderiza la plantilla y envía la lista de categorías


# PRODUCTOS DE UNA CATEGORÍA
def productos_por_categoria(request, slug):
    categoria = get_object_or_404(Categoria, slug=slug) # Busca la categoría por su "slug"

    productos = categoria.productos.all() # Obtiene todos los productos relacionados con esta categoría (gracias a related_name)

    return render(request, 'tienda/productos.html', { # Renderiza la plantilla y envía la categoría actual + sus productos

        'categoria': categoria,
        'productos': productos
    }) 

# DETALLE DE UN PRODUCTO

def detalle_producto(request, id):
    producto = get_object_or_404(Producto, id=id) # Busca el producto por su ID

    return render(request, 'tienda/detalle.html', {'producto': producto}) # Mostrar la información del producto
