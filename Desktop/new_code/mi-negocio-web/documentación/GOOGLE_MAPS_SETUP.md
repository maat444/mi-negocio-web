# 📍 Configuración de Google Maps - Guía Completa

## 🔑 Obtener API Key de Google Maps

### Paso 1: Crear Proyecto en Google Cloud Console

1. Ve a [Google Cloud Console](https://console.cloud.google.com/)
2. Crea una nueva cuenta de Google (si no tienes una)
3. Haz clic en "Crear Proyecto"
4. Dale un nombre: `MilRicurasMaps`
5. Espera a que se cree el proyecto

### Paso 2: Habilitar APIs Necesarias

1. En Google Cloud Console, abre el menu de "APIs y servicios"
2. Haz clic en "Habilitar APIs y servicios"
3. Busca y habilita estas APIs:
   - **Maps JavaScript API**
   - **Geolocation API** (para ubicación real-time)
   - **Directions API** (para rutas)

### Paso 3: Crear Credenciales (API Key)

1. Ve a "Credenciales" (en el menu izquierdo)
2. Haz clic en "Crear credenciales"
3. Selecciona "Clave de API"
4. Se generará tu API Key (algo como: `AIzaSyA1234567890abcdefg...`)
5. **Copia esta clave**

### Paso 4: Restringir la API Key

1. Haz clic en tu API Key
2. En "Restricciones de aplicación":
   - Selecciona "Sitios web HTTP (referrers)"
   - Agrega tu dominio (ejemplo: `localhost:5000` para desarrollo)
3. En "Restricción de API":
   - Selecciona solo las APIs que habilitaste
4. Haz clic en "Guardar"

---

## ⚙️ Configuración en tu Sitio Web

### 1. Actualizar index.html

Abre `templates/index.html` y busca esta línea (línea ~29):

```html
<script src="https://maps.googleapis.com/maps/api/js?key=AIzaSyA-abcDefg123...&language=es"></script>
```

**Reemplaza** `AIzaSyA-abcDefg123...` con tu API Key real:

```html
<script src="https://maps.googleapis.com/maps/api/js?key=TU_API_KEY_AQUI&language=es"></script>
```

**Ejemplo completo:**
```html
<script src="https://maps.googleapis.com/maps/api/js?key=AIzaSyDrEj4xmjMeJ1A2b3C4d5E6f7g8h9I0j1k&language=es"></script>
```

### 2. Actualizar Coordenadas en app.py

Abre `app.py` y busca esta sección (línea ~37):

```python
"latitude": 4.8547,  # Coordenadas GPS de Anapoima
"longitude": -74.1877,
"google_maps_url": "https://maps.app.goo.gl/TuEnlaceDeGoogleMaps",
```

#### 🔍 Cómo Obtener Coordenadas Exactas:

**Opción A: Desde Google Maps**
1. Abre [Google Maps](https://maps.google.com)
2. Busca tu dirección exacta
3. Haz clic derecho en el marcador
4. Haz clic en las coordenadas que aparecen
5. Se copiarán automáticamente: `4.8547, -74.1877`
6. Reemplaza en app.py:
   - `latitude: 4.8547`
   - `longitude: -74.1877`

**Opción B: Desde Google Maps Web**
1. Ve a tu ubicación en Google Maps
2. En la barra de búsqueda superior, verás las coordenadas
3. Son en formato: `latitud, longitud`

#### 🔗 Crear Enlace Compartido de Google Maps

1. En Google Maps, abre tu ubicación
2. Haz clic en el nombre/dirección en la parte superior
3. Haz clic en "Compartir"
4. Copia el enlace que dice "Copiar enlace"
5. En app.py, reemplaza:
   ```python
   "google_maps_url": "https://maps.app.goo.gl/TuEnlaceDeGoogleMaps",
   ```
   Con el enlace que copiaste

---

## 📝 Configuración Final en app.py

Tu configuración debe verse así (líneas 37-42):

```python
"address": "Carrera 2 número 1/70, Anapoima, Cundinamarca, Colombia",
"latitude": 4.8547,  # Reemplaza con tu latitud exacta
"longitude": -74.1877,  # Reemplaza con tu longitud exacta
"google_maps_url": "https://maps.app.goo.gl/abc123XyzAbc123",  # Tu enlace compartido
"social_media": {
```

---

## ✅ Verificación

Después de configurar todo:

1. Recarga el archivo `app.py` (reinicia el servidor)
2. Abre tu sitio en el navegador
3. Haz clic en el botón **📍 Ubicación** en el menú
4. Debería aparecer un modal con:
   - ✅ Mapa centrado en tu negocio
   - ✅ Marcador rojo en tu ubicación
   - ✅ Información del negocio
   - ✅ Botones para abrir Google Maps

---

## 🔴 Solución de Problemas

### "El mapa no aparece"
- Verifica que tu API Key esté correcta
- Asegúrate de haber habilitado "Maps JavaScript API"
- Comprueba que el dominio esté en la lista blanca

### "Error: Google is not defined"
- El script de Google Maps no cargó correctamente
- Verifica la conexión a internet
- Recarga la página

### "Las coordenadas no son precisas"
- Usa Google Maps directamente para obtener las coordenadas
- Haz clic exactamente en la ubicación de tu negocio
- Reemplaza los valores correctamente

### "La ubicación del usuario no se obtiene"
- El navegador debe permitir acceso a la ubicación
- El sitio debe estar en HTTPS en producción (HTTP solo en desarrollo)
- El usuario debe dar permiso cuando se le solicite

---

## 🌍 Características del Sistema

✅ **Mapa interactivo** con zoom y desplazamiento
✅ **Marcador rojo** para tu negocio
✅ **Información popup** con detalles
✅ **Geolocalización en tiempo real** del usuario
✅ **Marcador azul** para ubicación del usuario
✅ **Línea directa** entre usuario y negocio
✅ **Cálculo de distancia** automático
✅ **Vista de satélite** disponible
✅ **Street View** disponible
✅ **Responsive** en móviles y desktop

---

## 📱 Uso en Móviles

En dispositivos móviles, cuando el usuario:

1. Abre el modal de ubicación
2. Hace clic en **"Mi Ubicación Actual"**
3. El navegador solicita permiso de ubicación
4. Se muestra la distancia exacta
5. Puede hacer clic en **"Abrir en Google Maps"** para navegar

---

## 💡 Consejos

- Mantén tu API Key privada (no la compartas públicamente)
- Usa restricciones de dominio para evitar uso no autorizado
- Para producción, configura un dominio específico
- Monitorea el uso de tu API Key en Google Cloud Console

---

**¿Necesitas ayuda? Verifica:**
1. ✅ API Key configurada correctamente
2. ✅ APIs habilitadas en Google Cloud
3. ✅ Coordenadas precisas en app.py
4. ✅ Permisos de ubicación habilitados en el navegador

---

**Última actualización**: 5 de diciembre de 2025
