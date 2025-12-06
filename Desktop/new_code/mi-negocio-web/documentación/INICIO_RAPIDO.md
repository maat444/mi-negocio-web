# 🎂 Sistema de Productos - Guía Rápida de Inicio

## ✅ ¿QUÉ ESTÁ HECHO?

Tu sitio web ahora tiene un **sistema de productos completamente funcional**:

- ✅ 3 categorías (Tortas, Postres, Bebidas)
- ✅ 9 productos predefinidos
- ✅ Modal interactivo
- ✅ Integración con WhatsApp
- ✅ Imágenes optimizadas
- ✅ Diseño responsive

---

## 🚀 EMPIEZA AQUÍ (3 PASOS)

### **Paso 1: Ver el Sistema Funcionando**
```
$ python app.py
Abre: http://172.20.10.3:5000
Baja a "Mil Ricuras Pastelería"
Haz clic en "🎂 Tortas y pedidos especiales"
```

### **Paso 2: Agregar tus Fotos**

**Opción más fácil: Squoosh.app**

```
1. Abre https://squoosh.app
2. Sube tu foto
3. Redimensiona a 400x300 px
4. Comprime (calidad 75-85%)
5. Descarga (debe ser < 80 KB)
6. Copia a la carpeta correcta
```

**Mapeo de archivos:**

```
torta-tres-leches.jpg    → static/images/productos/tortas/
torta-milkyway.jpg       → static/images/productos/tortas/
torta-ponque.jpg         → static/images/productos/tortas/

brazo-de-reina.jpg       → static/images/productos/postres/
milhojas.jpg             → static/images/productos/postres/
brownie.jpg              → static/images/productos/postres/

jugo-natural.jpg         → static/images/productos/bebidas/
cafe.jpg                 → static/images/productos/bebidas/
batido.jpg               → static/images/productos/bebidas/
```

### **Paso 3: Personalizar (Opcional)**

Edita `app.py` línea ~71:

```python
products_data = {
    "tortas": {
        "products": [
            {
                "name": "Tu nombre aquí",
                "description": "Tu descripción aquí",
                "price": 35000,  # Tu precio aquí
                "image": "/static/images/productos/tortas/tu-archivo.jpg"
            }
        ]
    }
}
```

---

## 📚 DOCUMENTACIÓN

| Archivo | Contenido |
|---------|-----------|
| **TUTORIAL_IMAGENES.md** | ⭐ Empieza por aquí - Paso a paso con imágenes |
| **GUIA_IMAGENES_PRODUCTOS.md** | Especificaciones técnicas detalladas |
| **PRODUCTOS_TAREAS.md** | Qué se implementó |
| **README_PRODUCTOS.md** | Guía completa del sistema |
| **app.py** | Backend - Edita aquí los datos |
| **templates/index.html** | Frontend - Modal de productos |
| **static/css/style.css** | Estilos - Personaliza colores |
| **static/js/main.js** | JavaScript - Lógica del sistema |

---

## ⚡ DATO: LO MÁS IMPORTANTE

**→ LEE ESTO PRIMERO:**

```
1. TUTORIAL_IMAGENES.md (5 minutos)
2. Agrega tus fotos (5 minutos)
3. Listo! 🚀 (10 minutos total)
```

---

## 🎯 FLUJO RÁPIDO

```
Usuario hace clic en "🎂 Tortas"
        ↓
Se abre modal con los productos
        ↓
Ve: Foto, Nombre, Descripción, Precio
        ↓
Hace clic en un producto
        ↓
Se abre WhatsApp con mensaje pre-escrito
        ↓
¡A vender! 💰
```

---

## 🎨 3 COSAS QUE PUEDES PERSONALIZAR

### 1. **Agregar Imágenes de tus Productos**
Más importante - Sin imágenes es aburrido

### 2. **Cambiar Precios**
En `app.py` - Actualiza los números

### 3. **Cambiar Descripciones**
En `app.py` - Adapta al texto

---

## 📍 CARPETAS IMPORTANTES

```
mi-negocio-web/
├── static/images/productos/
│   ├── tortas/          ← COPIA TUS FOTOS AQUÍ
│   ├── postres/         ← COPIA TUS FOTOS AQUÍ
│   └── bebidas/         ← COPIA TUS FOTOS AQUÍ
└── app.py               ← EDITA AQUÍ LOS DATOS
```

---

## ❓ PREGUNTAS RÁPIDAS

**P: ¿Por dónde empiezo?**
R: Lee `TUTORIAL_IMAGENES.md` (5 minutos)

**P: ¿Cómo agrego mis fotos?**
R: Squoosh.app → Optimiza → Copia a carpeta

**P: ¿Cómo cambio precios?**
R: Edita `app.py` línea ~71

**P: ¿Por qué no veo las imágenes?**
R: Verifica que estén en la carpeta correcta + recarga

---

## ✅ PRÓXIMAS ACCIONES

- [ ] Lee `TUTORIAL_IMAGENES.md`
- [ ] Optimiza tus 9 fotos con Squoosh.app
- [ ] Copialas a las carpetas correctas
- [ ] Personaliza precios/descripciones (opcional)
- [ ] Recarga el navegador
- [ ] ¡Listo! 🎉

---

**⏱️ Tiempo total: ~15 minutos**

**📞 ¿Dudas? Consulta la documentación incluida**

*Última actualización: 04/12/2025*
