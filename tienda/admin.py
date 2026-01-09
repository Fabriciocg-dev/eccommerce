from django.contrib import admin #Importamos admin para poder registrar modelos en el panel de administración
from .models import Categoria, Producto #Importamos los modelos que queremos mostrar en el panel

# Register your models here.

#   ADMIN DE CATEGORÍA
@admin.register(Categoria)  # Registramos el modelo Categoria en el admin
class CategoriaAdmin(admin.ModelAdmin):  
    # list_display: columnas que se mostrarán en la lista del admin
    list_display = ('nombre', 'descripcion')  

    # search_fields: campos por los que se puede buscar
    search_fields = ('nombre',)


#   ADMIN DE PRODUCTO
@admin.register(Producto)  # Registramos el modelo Producto en el admin
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'categoria', 'stock', 'disponible')# list_display: columnas visibles en la tabla del admin
    list_filter = ('categoria', 'disponible')#list_filter: filtros en la barra lateral
    search_fields = ('nombre',) # search_fields: barra de búsqueda por estos campos

