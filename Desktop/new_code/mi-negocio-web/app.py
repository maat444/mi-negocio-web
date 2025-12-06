"""
Aplicación Flask para sitio web de pequeño negocio.
Autor: [universomaat444]
Fecha: [04/12/2025]
Descripción: Sitio web profesional para negocio emergente.
"""

from flask import Flask, render_template, jsonify, request
import os
import json
from pydub import AudioSegment
from markdown2 import markdown

# ============================================================================
# CARGAR DATOS DESDE ARCHIVOS JSON Y MARKDOWN
# ============================================================================
def load_json_file(filename):
    """Carga un archivo JSON desde la carpeta config/."""
    config_path = os.path.join(os.path.dirname(__file__), 'config', filename)
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {config_path}")
        return {}
    except json.JSONDecodeError as e:
        print(f"Error al parsear JSON en {filename}: {e}")
        return {}

def load_markdown_file(filename):
    """Carga un archivo Markdown desde la carpeta config/ y lo convierte a HTML."""
    config_path = os.path.join(os.path.dirname(__file__), 'config', filename)
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            markdown_content = f.read()
            return markdown(markdown_content, extras=['tables', 'fenced-code-blocks'])
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {config_path}")
        return "<p>Contenido no disponible</p>"
    except Exception as e:
        print(f"Error al procesar Markdown {filename}: {e}")
        return "<p>Error al cargar contenido</p>"

# Cargar datos de configuración
business_info = load_json_file('business_info.json')
carousel_images = load_json_file('carousel_images.json')
products_data = load_json_file('products_data.json')
nosotros_section = load_json_file('nosotros_section.json')

# Cargar y convertir Markdown
nosotros_descripcion_html = load_markdown_file('nosotros_descripcion.md')

app = Flask(__name__)

# Configuración básica
app.config['SECRET_KEY'] = 'clave-secreta-para-produccion-cambiar'  # CAMBIAR EN PRODUCCIÓN
app.config['SITE_NAME'] = business_info.get('name', 'MIL RICURAS PASTELERÍA')
app.config['CONTACT_PHONE'] = business_info.get('phone', '+57 3133490296')
app.config['CONTACT_EMAIL'] = business_info.get('email', 'metodoricuras@gmail.com')
app.config['BUSINESS_ADDRESS'] = business_info.get('address', 'Carrera 2 número 1/70, Anapoima, Colombia')

# Información del audio de bienvenida
audio_welcome = {
    "enabled": True,
    "file_path": "/static/audio/welcome.mp3",
    "autoplay": False,  # Cambiar a True si quieres reproducción automática
    "show_modal": True   # Mostrar modal en primera visita
}

@app.route('/')
def index():
    """Página principal del sitio web."""
    return render_template(
        'index.html',
        business=business_info,
        carousel_images=carousel_images,
        nosotros=nosotros_section,
        nosotros_descripcion=nosotros_descripcion_html,
        page_title=business_info["name"]
    )

@app.route('/api/business-info')
def get_business_info():
    """Endpoint API para obtener información del negocio (útil para futuras integraciones)."""
    return jsonify(business_info)

@app.route('/api/carousel-images')
def get_carousel_images():
    """Endpoint API para obtener imágenes del carrusel."""
    return jsonify(carousel_images)

@app.route('/api/contact', methods=['POST'])
def contact_form():
    """Endpoint para manejar envíos de formulario de contacto (si se agrega en el futuro)."""
    try:
        data = request.json
        # Aquí se procesaría el formulario de contacto
        # En producción, integrar con servicio de email o base de datos
        return jsonify({"success": True, "message": "Mensaje recibido"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 400

@app.route('/api/location')
def get_location():
    """Endpoint API para obtener la ubicación del negocio (coordenadas GPS)."""
    return jsonify({
        "name": business_info["name"],
        "address": business_info["address"],
        "latitude": business_info["latitude"],
        "longitude": business_info["longitude"],
        "phone": business_info["phone"],
        "whatsapp": business_info["whatsapp"],
        "google_maps_url": business_info["google_maps_url"]
    })

@app.route('/api/products')
def get_all_products():
    """Endpoint API para obtener todas las categorías de productos."""
    # Retornar solo información básica de categorías (sin productos)
    categories = {}
    for category_key, category_data in products_data.items():
        categories[category_key] = {
            "title": category_data["title"],
            "description": category_data["description"],
            "emoji": category_data["emoji"],
            "product_count": len(category_data["products"])
        }
    return jsonify(categories)

@app.route('/api/products/<category>')
def get_products_by_category(category):
    """Endpoint API para obtener productos de una categoría específica."""
    category = category.lower()
    
    if category not in products_data:
        return jsonify({
            "success": False,
            "message": f"Categoría '{category}' no encontrada",
            "available_categories": list(products_data.keys())
        }), 404
    
    category_info = products_data[category]
    return jsonify({
        "success": True,
        "category": category,
        "title": category_info["title"],
        "description": category_info["description"],
        "emoji": category_info["emoji"],
        "products": category_info["products"]
    })

# Ruta para vista de administración (protegida en producción)
@app.route('/admin')
def admin_panel():
    """Panel de administración para actualizar contenido (proteger en producción)."""
    # En producción, agregar autenticación y autorización
    return "Panel de administración - En desarrollo"

# Ruta para servir el archivo de audio (si quieres manejarlo dinámicamente)
@app.route('/audio/welcome')
def get_welcome_audio():
    """Sirve el archivo de audio de bienvenida."""
    # En producción, esto podría venir de una base de datos o sistema de archivos
    return app.send_static_file('audio/welcome.mp3')

def normalize_audio(input_path, output_path=None):
    """
    Normaliza el volumen de un archivo de audio.
    Requiere: pip install pydub
    """
    try:
        if output_path is None:
            output_path = input_path
            
        # Cargar el audio
        audio = AudioSegment.from_file(input_path)
        
        # Normalizar a -20 dBFS (estándar para audio web)
        normalized_audio = audio.normalize(headroom=20)
        
        # Exportar con mejor calidad
        normalized_audio.export(
            output_path, 
            format="mp3",
            bitrate="128k",
            parameters=["-q:a", "2"]  # Calidad 2 (0=mejor, 9=peor)
        )
        
        print(f"Audio normalizado y guardado en: {output_path}")
        return True
        
    except Exception as e:
        print(f"Error normalizando audio: {e}")
        return False

# Puedes llamar a esta función después de subir el audio
# normalize_audio('static/audio/welcome.mp3')

if __name__ == '__main__':
    # En producción, usar un servidor WSGI como Gunicorn
    app.run(debug=True, host='0.0.0.0', port=5000)