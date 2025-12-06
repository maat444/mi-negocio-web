# 🎬 Tutorial Video: Cómo Subir y Optimizar Imágenes de Productos

## 🎥 Versión Rápida (2 minutos)

### Opción Recomendada: Usar Squoosh.app

**Paso 1: Abre Squoosh**
```
1. Ve a https://squoosh.app en tu navegador
2. No necesita descargar nada
```

**Paso 2: Sube tu foto**
```
1. Haz clic en "Select an image"
2. Elige la foto del producto desde tu computadora
3. La foto aparecerá en la pantalla
```

**Paso 3: Redimensiona**
```
1. En la izquierda, busca la opción "Resize"
2. Ancho: 400
3. Alto: 300
4. Aplica
```

**Paso 4: Comprime**
```
1. En la izquierda, verifica que esté en JPEG
2. En "Quality" ajusta a 75-85 (con el slider)
3. Mira el tamaño abajo: debe ser < 80 KB
```

**Paso 5: Descarga**
```
1. Haz clic en el botón "Download" (esquina inferior derecha)
2. Se guardará en tu carpeta Descargas
```

**Paso 6: Renombra correctamente**
```
Abre Descargas → Click derecho en la imagen → Renombrar

Nombres correctos:
- torta-tres-leches.jpg ✅
- brazo-de-reina.jpg ✅
- jugo-natural.jpg ✅

Nombres incorrectos:
- Torta Tres Leches.jpg ❌ (mayúsculas y espacios)
- torta_tres_leches.jpg ❌ (guión bajo en lugar de guión)
```

**Paso 7: Mueve a la carpeta correcta**
```
En tu explorador de archivos:

C:\Users\Usuario\Desktop\new_code\mi-negocio-web\static\images\productos\
├── tortas\
│   └── [Copiar aquí torta-tres-leches.jpg, torta-milkyway.jpg, etc]
├── postres\
│   └── [Copiar aquí brazo-de-reina.jpg, milhojas.jpg, brownie.jpg]
└── bebidas\
    └── [Copiar aquí jugo-natural.jpg, cafe.jpg, batido.jpg]
```

---

## 🎯 Mapeo de Imágenes → Carpetas

### Categoría: TORTAS

| Nombre del Archivo | Carpeta | Producto |
|---|---|---|
| `torta-tres-leches.jpg` | `tortas/` | Torta Tres Leches |
| `torta-milkyway.jpg` | `tortas/` | Torta MilkyWay |
| `torta-ponque.jpg` | `tortas/` | Ponqué Tradicional |

### Categoría: POSTRES

| Nombre del Archivo | Carpeta | Producto |
|---|---|---|
| `brazo-de-reina.jpg` | `postres/` | Brazo de Reina |
| `milhojas.jpg` | `postres/` | Milhojas |
| `brownie.jpg` | `postres/` | Brownies Artesanales |

### Categoría: BEBIDAS

| Nombre del Archivo | Carpeta | Producto |
|---|---|---|
| `jugo-natural.jpg` | `bebidas/` | Jugo Natural de Frutas |
| `cafe.jpg` | `bebidas/` | Café Especial |
| `batido.jpg` | `bebidas/` | Batido Nutritivo |

---

## 📍 Rutas Exactas en Windows

Abre tu explorador y navega aquí:

```
C:\Users\[Tu Usuario]\Desktop\new_code\mi-negocio-web\static\images\productos\
```

Ejemplo completo en tu computadora:

```
C:\Users\Usuario\Desktop\new_code\mi-negocio-web\
├── static/
│   ├── css/
│   ├── js/
│   ├── audio/
│   └── images/
│       └── productos/          ← AQUÍ VAS
│           ├── tortas/         ← Pon torta-tres-leches.jpg aquí
│           │   ├── torta-tres-leches.jpg
│           │   ├── torta-milkyway.jpg
│           │   └── torta-ponque.jpg
│           │
│           ├── postres/        ← Pon brazo-de-reina.jpg aquí
│           │   ├── brazo-de-reina.jpg
│           │   ├── milhojas.jpg
│           │   └── brownie.jpg
│           │
│           └── bebidas/        ← Pon jugo-natural.jpg aquí
│               ├── jugo-natural.jpg
│               ├── cafe.jpg
│               └── batido.jpg
```

---

## 🔍 Verificación Final

Después de copiar las imágenes:

✅ **Verifica esto en tu computadora:**

1. Abre explorador → Navega a `static/images/productos/tortas/`
2. Busca `torta-tres-leches.jpg`
3. Click derecho → Propiedades
4. Verifica:
   - Tamaño: **20 - 80 KB** ✅
   - Nombre: **torta-tres-leches.jpg** ✅

---

## 🌐 Verifica en el Navegador

1. Abre http://172.20.10.3:5000 en tu navegador
2. Baja a la sección "Mil Ricuras Pastelería"
3. Verás 3 tarjetas:
   - 🎂 Tortas y pedidos especiales
   - 🍰 Postres y Galletas
   - 🥤 Bebidas y más

4. **Haz clic en una tarjeta** (ej: "Tortas")
5. Se abrirá un modal con los productos
6. Si ves las fotos → ¡**Perfecto! ✅**

---

## 🐛 Solución de Problemas

### Problema: No veo las imágenes

**Solución 1: Verifica la ruta**
- Las imágenes deben estar en: `static/images/productos/tortas/torta-tres-leches.jpg`
- NO en: `static/images/productos/tortas/Torta Tres Leches.jpg` (mal escrito)

**Solución 2: Reinicia el servidor**
- Presiona Ctrl+C en la terminal donde corre Flask
- Vuelve a ejecutar: `python app.py`
- Abre el navegador y limpia caché: Ctrl+Shift+Delete

**Solución 3: Verifica nombres exactos**
```
Nombres correctos:
✅ torta-tres-leches.jpg
✅ brazo-de-reina.jpg
✅ jugo-natural.jpg

Nombres incorrectos:
❌ Torta-Tres-Leches.jpg
❌ torta_tres_leches.jpg
❌ torta_tres_leches.png
```

### Problema: Las imágenes son muy grandes (> 100 KB)

**Solución:**
- Vuelve a Squoosh
- Baja la calidad a 70-75%
- Asegúrate que el resultado sea < 80 KB

### Problema: Las imágenes se ven pixeladas

**Solución:**
- Probablemente comprimiste demasiado
- Sube la calidad a 85% en Squoosh
- Verifica que la imagen original tenga buena resolución (> 800x600)

---

## 📸 Ejemplo: Subir Primera Imagen

### Tengo esta foto:
- Archivo: `mi-torta.jpg` (tamaño: 5 MB)
- Ubicación: Carpeta Descargas
- Es una foto de mi Torta Tres Leches

### Sigo estos pasos:

1. **Abro Squoosh**: https://squoosh.app

2. **Subo la foto**:
   - Click en "Select an image"
   - Busco `mi-torta.jpg` en Descargas
   - Click abrir

3. **Redimensiono**:
   - Ancho: 400
   - Alto: 300
   - Click "Apply"

4. **Comprimu**:
   - Formato: JPEG (ya está)
   - Calidad: 80% (muevo el slider)
   - Veo que bajó a 45 KB ✅

5. **Descargo**:
   - Click "Download"
   - Se guarda en Descargas

6. **Renombro**:
   - En Descargas, click derecho
   - Renombrar
   - Cambio a: `torta-tres-leches.jpg`

7. **Muevo a la carpeta correcta**:
   - Corto el archivo (Ctrl+X)
   - Navego a: `C:\Users\Usuario\Desktop\new_code\mi-negocio-web\static\images\productos\tortas\`
   - Pego (Ctrl+V)

8. **Listo!** ✅

---

## 📋 Checklist Final

Antes de usar tus imágenes:

- [ ] Las 9 imágenes están optimizadas (< 80 KB cada una)
- [ ] Todas tienen dimensiones 400x300 px
- [ ] Los nombres son correctos (minúsculas, guiones)
- [ ] Están en las carpetas correctas (tortas/, postres/, bebidas/)
- [ ] El servidor Flask está corriendo
- [ ] He recargado el navegador (Ctrl+R o Ctrl+Shift+R)
- [ ] Las imágenes aparecen cuando hago clic en las categorías

---

## 🚀 Próximos Pasos

Una vez tengas las imágenes:

1. **Opcional: Actualizar descripciones** en `app.py`
   - Las descripciones se pueden personalizar

2. **Opcional: Cambiar precios** en `app.py`
   - Edita los valores de `"price"`

3. **Publicar el sitio**
   - Deploy en servidor de producción (cuando esté listo)

4. **Agregar más productos**
   - Simplemente agrega más objetos al array de `products` en `app.py`

---

## 💬 Ejemplo: Personalizar Descripción

Abre `app.py` y busca esto:

```python
{
    "id": 1,
    "name": "Torta Tres Leches",
    "description": "Deliciosa torta con tres leches frescas, esponjosa y jugosa",  # ← EDITA AQUÍ
    "price": 35000,
    "currency": "COP",
    "image": "/static/images/productos/tortas/torta-tres-leches.jpg"
},
```

Puedes cambiar a:

```python
"description": "Mi torta tres leches especial hecha con leche condensada, evaporada y crema. ¡Disponible bajo pedido!",
```

---

## ⏱️ Tiempo Total

- Optimizar 1 imagen: 30 segundos (con Squoosh)
- Copiar 9 imágenes a carpetas: 2 minutos
- **Total: ~5 minutos** ⚡

---

¡**Listo! Ahora tu sitio web mostrará hermosas imágenes de tus productos.** 🎉
