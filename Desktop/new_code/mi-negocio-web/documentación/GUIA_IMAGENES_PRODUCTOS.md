# 📸 Guía Completa: Imágenes de Productos

## 📁 Estructura de Carpetas

Las imágenes de productos deben organizarse en la siguiente estructura:

```
static/images/productos/
├── tortas/
│   ├── torta-tres-leches.jpg
│   ├── torta-milkyway.jpg
│   └── torta-ponque.jpg
├── postres/
│   ├── brazo-de-reina.jpg
│   ├── milhojas.jpg
│   └── brownie.jpg
└── bebidas/
    ├── jugo-natural.jpg
    ├── cafe.jpg
    └── batido.jpg
```

---

## 🎨 Especificaciones Técnicas

### Dimensiones
- **Ancho**: 400px
- **Alto**: 300px
- **Relación de Aspecto**: 4:3 (importante para mantener consistencia)

### Formato de Archivo
- **Formato Preferido**: JPG (máxima compresión, mejor velocidad)
- **Alternativa**: PNG (solo si necesitas transparencia)
- **Avanzado**: WebP (formatos modernos, máxima compresión)

### Tamaño de Archivo
- **Máximo**: 80 KB por imagen
- **Objetivo**: 40-60 KB
- **Mínimo**: 30 KB (si compromete calidad, aumentar)

### Calidad
- **Compresión**: 75-85%
- **DPI**: 72 (estándar para web)
- **Perfil de Color**: sRGB

---

## 🛠️ Herramientas Recomendadas

### **Opción 1: Online (Más Fácil - Gratis)**

#### 1️⃣ TinyJPG / TinyPNG
- **Sitio**: https://tinyjpg.com
- **Ventajas**: 
  - Drag & drop simple
  - Comprime hasta 80% sin perder calidad
  - Gratis hasta 20 imágenes por mes
  - Carga directa: Sube → Descarga

**Pasos:**
1. Ve a https://tinyjpg.com
2. Arrastra tus imágenes JPG/PNG
3. Descarga las versiones comprimidas
4. Renombra según la estructura de carpetas

#### 2️⃣ Squoosh (Google)
- **Sitio**: https://squoosh.app
- **Ventajas**:
  - Gratis, sin límite de imágenes
  - Convierte a WebP
  - Vista previa en tiempo real
  - Control de compresión

**Pasos:**
1. Ve a https://squoosh.app
2. Sube tu imagen
3. En "Format" elige "JPEG"
4. Ajusta calidad con el slider (75-85)
5. Descarga

#### 3️⃣ ImageOptim (Compatible con Windows)
- **Sitio**: https://imageoptim.com/versions
- **Ventajas**:
  - Aplicación de escritorio
  - Procesa múltiples archivos
  - Optimización automática
- **Descargar Windows**: https://imageoptim.com/command-line

---

### **Opción 2: Desktop (Más Control)**

#### 📱 Paint.NET (Windows - Recomendado)
1. Descargar: https://www.getpaint.net/
2. Abrir imagen en Paint.NET
3. `Imagen → Redimensionar → 400x300 píxeles`
4. `Archivo → Exportar Como → JPG`
5. Calidad: 85% (slider de compresión)

#### 🖼️ GIMP (Windows - Alternativa Profesional)
1. Descargar: https://www.gimp.org/
2. `Imagen → Escala imagen → 400x300`
3. `Archivo → Exportar como → .jpg`
4. Opciones: Calidad 85

---

## 📋 Checklist Paso a Paso

### Para Cada Imagen:

- [ ] **Tamaño físico**: 400x300 px exactamente
- [ ] **Formato**: JPG
- [ ] **Tamaño archivo**: < 80 KB
- [ ] **Calidad visual**: Sin pixelado ni artefactos
- [ ] **Nombre**: minúsculas, sin espacios, guiones
  - ✅ `torta-tres-leches.jpg`
  - ❌ `Torta Tres Leches.jpg`
  - ❌ `torta tres leches.JPG`

### Carpetas:
- [ ] Crear carpeta `static/images/productos/`
- [ ] Crear subcarpetas: `tortas/`, `postres/`, `bebidas/`
- [ ] Copiar imágenes a sus respectivas carpetas

---

## 🚀 Proceso Rápido (Menos de 5 minutos)

### Si tienes varias imágenes:

**Mejor opción: Squoosh**

1. Abre https://squoosh.app en tu navegador
2. Para cada imagen:
   ```
   Archivo → Subir
   → Redimensionar: 400x300
   → Formato: JPEG
   → Calidad: 75-85
   → Descargar
   → Guardar en la carpeta correcta
   ```

---

## 📊 Tabla Comparativa de Herramientas

| Herramienta | Windows | Gratis | Lote | Calidad | Dificultad |
|---|---|---|---|---|---|
| TinyJPG | ✅ | ⚠️ (20/mes) | ✅ | 9/10 | 1/10 |
| Squoosh | ✅ | ✅ | ✅ | 9/10 | 2/10 |
| Paint.NET | ✅ | ✅ | ⚠️ | 8/10 | 3/10 |
| GIMP | ✅ | ✅ | ✅ | 10/10 | 5/10 |

---

## 💡 Consejos de Fotografía para Productos

1. **Iluminación**: Luz natural o LED blanco
2. **Fondo**: Limpio y neutro (blanco, gris claro)
3. **Ángulo**: 45° frontal o desde arriba
4. **Enfoque**: Producto nítido, fondo ligeramente desenfocado
5. **Resolución**: Al menos 1600x1200 px para editar después

---

## ⚡ Optimización en el Servidor

El sitio web ya tiene configurado:

✅ **Lazy loading** - Las imágenes cargan cuando son visibles
✅ **Cache del navegador** - Se guardan localmente
✅ **Compresión GZIP** - Transferencia rápida
✅ **CSS optimizado** - Mínimo impact en velocidad

---

## 📝 Actualizar Productos en app.py

Una vez tengas tus imágenes optimizadas, actualiza los nombres en `app.py`:

```python
products_data = {
    "tortas": {
        "products": [
            {
                "id": 1,
                "name": "Torta Tres Leches",
                "description": "Tu descripción aquí",
                "price": 35000,
                "image": "/static/images/productos/tortas/tu-archivo.jpg"  # ← Cambiar aquí
            },
            # ... más productos
        ]
    }
}
```

---

## 🔍 Verificar Tamaño de Archivo

**En Windows:**
1. Click derecho en la imagen
2. Propiedades → Tamaño

**En la web (TinyJPG/Squoosh):**
- Se muestra automáticamente

**Target**: Todas las imágenes < 80 KB

---

## 🎯 Velocidad Esperada

Con todas estas optimizaciones:

| Métrica | Velocidad |
|---|---|
| Carga inicial del sitio | < 2 segundos |
| Carga de productos | < 1 segundo |
| Scroll suave | 60 FPS |
| Lighthouse Score | 90+ |

---

## ❓ Preguntas Frecuentes

### P: ¿Puedo usar PNG en lugar de JPG?
**R:** Sí, pero JPG comprime mejor. PNG solo si necesitas transparencia.

### P: ¿Qué pasa si una imagen es más grande?
**R:** Se ajustará automáticamente, pero tardará más en cargar.

### P: ¿Puedo usar WebP?
**R:** Sí. Actualiza el nombre en `app.py` a `.webp` y usa Squoosh para convertir.

### P: ¿Cuántas imágenes puedo tener?
**R:** Sin límite, pero recomendamos 2-5 por categoría para mejor velocidad.

### P: ¿Cómo compruebo que está optimizado?
**R:** Abre DevTools (F12) → Network → Verifica que cada imagen sea < 80 KB

---

## 🔄 Flujo Completo

```
1. Tomar foto del producto (1600x1200 mín)
   ↓
2. Abrir en Squoosh.app
   ↓
3. Redimensionar a 400x300
   ↓
4. Ajustar calidad (75-85%)
   ↓
5. Descargar (< 80 KB)
   ↓
6. Guardar en static/images/productos/[categoría]/
   ↓
7. Actualizar nombre en app.py
   ↓
8. Recargar sitio - ¡Listo! ✅
```

---

## 📞 Soporte

Si tienes dudas sobre optimización:
- **TinyJPG Help**: https://tinyjpg.com/faq
- **Squoosh Docs**: https://github.com/GoogleChromeLabs/squoosh
- **Paint.NET Tutorial**: https://www.getpaint.net/doc/latest/
