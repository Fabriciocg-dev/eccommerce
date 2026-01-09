from PIL import Image, ImageDraw, ImageFont
import os

# Crear imagen 1200x300 con fondo minimalista
ancho = 1200
alto = 300
color_fondo = (248, 249, 250)  # Gris muy claro
color_texto = (51, 51, 51)     # Gris oscuro
color_linea = (51, 51, 51)     # Negro para líneas

# Crear imagen
img = Image.new('RGB', (ancho, alto), color_fondo)
draw = ImageDraw.Draw(img)

# Dibujar líneas decorativas
# Línea superior
draw.line([(0, 0), (ancho, 0)], fill=color_linea, width=2)
# Línea inferior
draw.line([(0, alto-1), (ancho, alto-1)], fill=color_linea, width=2)

# Línea L en la esquina superior izquierda
draw.line([(100, 100), (150, 100)], fill=color_linea, width=3)
draw.line([(100, 100), (100, 150)], fill=color_linea, width=3)

# Línea divisoria horizontal en medio
draw.line([(400, 210), (800, 210)], fill=(200, 200, 200), width=1)

# Intentar usar una fuente del sistema
try:
    font_titulo = ImageFont.truetype("C:\\Windows\\Fonts\\arial.ttf", 56)
    font_subtitulo = ImageFont.truetype("C:\\Windows\\Fonts\\arial.ttf", 18)
except:
    # Si no encuentra la fuente, usar la predeterminada
    font_titulo = ImageFont.load_default()
    font_subtitulo = ImageFont.load_default()

# Escribir texto
texto_titulo = "Mi Tienda"
texto_subtitulo = "Tienda de productos de calidad"

# Calcular posiciones para centrar
bbox_titulo = draw.textbbox((0, 0), texto_titulo, font=font_titulo)
ancho_titulo = bbox_titulo[2] - bbox_titulo[0]
x_titulo = (ancho - ancho_titulo) // 2

bbox_subtitulo = draw.textbbox((0, 0), texto_subtitulo, font=font_subtitulo)
ancho_subtitulo = bbox_subtitulo[2] - bbox_subtitulo[0]
x_subtitulo = (ancho - ancho_subtitulo) // 2

# Dibujar textos
draw.text((x_titulo, 80), texto_titulo, fill=color_texto, font=font_titulo)
draw.text((x_subtitulo, 170), texto_subtitulo, fill=(102, 102, 102), font=font_subtitulo)

# Guardar imagen
ruta_imagen = "static/img/banner.jpg"
img.save(ruta_imagen, quality=95)
print(f"✅ Banner creado exitosamente: {ruta_imagen}")
