# 📱 Guía de URLs para Redes Sociales

Aquí están los formatos correctos para agregar los enlaces a tus perfiles de redes sociales.

## 🔗 Formatos de URLs por Red Social

### 🔵 Facebook
```
https://www.facebook.com/tu_usuario_o_pagina
```
**Ejemplo:**
```
https://www.facebook.com/MiNegocioPasteleria
```

### 📸 Instagram
```
https://www.instagram.com/tu_usuario/
```
**Ejemplo:**
```
https://www.instagram.com/miNegocioPasteleria/
```

### 🎵 TikTok
```
https://www.tiktok.com/@tu_usuario
```
**Ejemplo:**
```
https://www.tiktok.com/@miNegocioPasteleria
```

---

## 📝 Cómo Configurar en app.py

Abre el archivo `app.py` y busca la sección de configuración del negocio. Deberías ver algo como esto:

```python
business = {
    'name': 'Mi Negocio',
    'description': 'Descripción del negocio',
    'slogan': 'Slogan',
    'whatsapp': '+1234567890',
    'social_media': {
        'facebook': 'https://www.facebook.com/MiNegocioPasteleria',
        'instagram': 'https://www.instagram.com/miNegocioPasteleria/',
        'tiktok': 'https://www.tiktok.com/@miNegocioPasteleria'
    }
}
```

### 📌 Pasos:

1. **Encuentra tu nombre de usuario** en cada red social
2. **Reemplaza** `tu_usuario` con tu nombre real
3. **Copia la URL completa** en el archivo `app.py`
4. **Guarda los cambios**

---

## 🚀 Ejemplo Completo

Si tu negocio se llama "Mil Ricuras Pastelería", las URLs serían:

```python
'social_media': {
    'facebook': 'https://www.facebook.com/MilRicurasPasteleria',
    'instagram': 'https://www.instagram.com/milricuraspasteleria/',
    'tiktok': 'https://www.tiktok.com/@milricuraspasteleria'
}
```

---

## ✅ Verificación

Después de agregar las URLs:

1. Recarga el archivo `app.py` (si está en ejecución, reinicia el servidor)
2. Ve a la página web
3. Desplázate hacia abajo hasta la sección "Síguenos en Redes Sociales"
4. Verifica que los iconos aparezcan (Facebook, Instagram, TikTok)
5. Haz clic en cada uno para confirmar que van a tu perfil correcto

---

## 📲 Nota Importante

- Los enlaces deben tener el protocolo `https://` completo
- Instagram necesita la diagonal final `/`
- TikTok requiere el símbolo `@` antes del usuario
- Si dejas un campo vacío en `social_media`, ese icono no aparecerá en la página

---

**Última actualización**: 5 de diciembre de 2025
