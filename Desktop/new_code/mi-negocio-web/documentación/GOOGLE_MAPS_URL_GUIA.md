# 🗺️ Guía Visual: Cómo Obtener tu Enlace de Google Maps

## 📍 Para Obtener tu URL de Google Maps Compartida

### **Paso 1: Abre Google Maps**
1. Ve a [Google Maps](https://maps.google.com)
2. En la barra de búsqueda superior, escribe tu dirección completa:
   ```
   Carrera 2 número 1/70, Anapoima, Cundinamarca, Colombia
   ```
3. Presiona Enter o haz clic en la ubicación que aparece

### **Paso 2: Ubicación en el Mapa**
- Debería aparecer un marcador rojo en tu ubicación exacta
- Verás un panel en la izquierda o abajo con la información

### **Paso 3: Haz Clic Derecho en el Marcador**
1. Busca el marcador rojo en el mapa
2. **Haz clic derecho** sobre el marcador
3. Verás un menú que dice: **"¿Qué hay aquí?"**
4. Se abrirá un panel inferior mostrando:
   - Las coordenadas (ejemplo: `4.8547, -74.1877`)
   - La dirección

### **Paso 4: Copia las Coordenadas**
En el panel inferior, verás algo como esto:
```
4.8547, -74.1877
Carrera 2 número 1/70, Anapoima...
```

**Copia estos números:**
- **Primer número (4.8547)** = LATITUDE (latitud)
- **Segundo número (-74.1877)** = LONGITUDE (longitud)

---

## 🔗 Para Obtener el Enlace Compartido

### **Método 1: Desde el Panel de Información (Recomendado)**

1. Una vez que hayas buscado tu ubicación en Google Maps
2. En el panel izquierdo o inferior, busca **el nombre/dirección**
3. Verás varios botones: 🔗 **"Compartir"** 💾 📍
4. Haz clic en **"Compartir"** (botón con símbolo de cadena/eslabón)

### **Método 2: Desde el Menú de Opciones**

1. En Google Maps, con tu ubicación en pantalla
2. Haz clic en **el ícono de 3 puntos** (⋮) arriba
3. Selecciona **"Compartir o insertar mapa"**
4. Copia el enlace que aparece

### **Método 3: Opción de Copiar Enlace Rápido**

En el panel de información:
1. Verás **"Copiar enlace"** o **"Copy link"**
2. Haz clic y se copiará automáticamente al portapapeles
3. Se verá algo como:
   ```
   https://maps.app.goo.gl/abc123XyzQwerty
   ```

---

## 📋 Lo que Copiarás

### **Coordenadas** (del clic derecho):
```
4.8547, -74.1877
```

### **Enlace Compartido** (del botón Compartir):
```
https://maps.app.goo.gl/abc123XyzQwerty
```

---

## ✏️ Cómo Actualizar app.py

Una vez que tengas los datos, abre `app.py` y reemplaza:

### **ANTES:**
```python
"address": "Carrera 2 número 1/70, Anapoima, Colombia",
"latitude": 4.8547,  # EJEMPLO - REEMPLAZAR
"longitude": -74.1877,  # EJEMPLO - REEMPLAZAR
"google_maps_url": "https://maps.app.goo.gl/TuEnlaceDeGoogleMaps",  # REEMPLAZAR
```

### **DESPUÉS (con tus datos):**
```python
"address": "Carrera 2 número 1/70, Anapoima, Colombia",
"latitude": 4.8547,  # Tus números exactos
"longitude": -74.1877,  # Tus números exactos
"google_maps_url": "https://maps.app.goo.gl/abc123XyzQwerty",  # Tu enlace
```

---

## 🎬 Resumen Rápido

| Dato | Cómo Obtenerlo | Ejemplo |
|------|----------------|---------|
| **Coordenadas** | Clic derecho en mapa → números | `4.8547, -74.1877` |
| **Latitud** | Primer número | `4.8547` |
| **Longitud** | Segundo número | `-74.1877` |
| **Enlace** | Botón "Compartir" → "Copiar" | `https://maps.app.goo.gl/xyz` |

---

## ⚠️ Errores Comunes

❌ **No copies** `https://www.google.com/maps/place/...` (enlace largo)
✅ **Copia** `https://maps.app.goo.gl/...` (enlace corto compartible)

❌ **No uses** números aproximados
✅ **Usa** las coordenadas exactas que Google te muestra

---

## 🧪 Prueba tu Configuración

Después de actualizar `app.py`:

1. **Guarda el archivo**
2. **Reinicia el servidor** (Ctrl+C y `python app.py` nuevamente)
3. **Abre tu sitio** en el navegador
4. **Haz clic en "📍 Ubicación"** en el menú
5. **Debería aparecer** el mapa con tu ubicación exacta
6. Verifica que el marcador esté en la ubicación correcta

---

## 💡 Consejo Extra

Si quieres **personalizar aún más** tu ubicación en el mapa:

1. Abre Google Maps
2. Busca tu dirección
3. Usa el modo de vista satelital para verificar que sea exacto
4. Obtén las coordenadas desde esa ubicación exacta
5. Reemplaza los valores en app.py

---

**¿Ya tienes tu enlace? Reemplaza en app.py y ¡listo! 🚀**
