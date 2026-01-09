from django.urls import path  # Permite definir rutas/URLs
from . import views           # Importa nuestras vistas (funciones que mostrarán páginas)

# Lista de URLs propias de la app "tienda"
urlpatterns = [
    path('', views.lista_categorias, name='lista_categorias'),
    path('categorias/', views.lista_categorias, name='categorias'),
    path('categoria/<slug:slug>/', views.productos_por_categoria, name='productos_por_categoria'),
    path('producto/<int:id>/', views.detalle_producto, name='detalle_producto'),
]
