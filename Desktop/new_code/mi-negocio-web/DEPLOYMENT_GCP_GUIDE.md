# 🚀 GUÍA DE DEPLOYMENT - GOOGLE CLOUD PLATFORM (CLOUD RUN)

## 📋 PRE-REQUISITOS

### 1. **Cuenta de Google Cloud Platform**
- [ ] Crear cuenta en [Google Cloud Console](https://console.cloud.google.com)
- [ ] Activar billing (necesario para crear proyecto)
- [ ] Free tier: $300 crédito inicial + siempre free

### 2. **GitHub (para auto-deploy)**
- [ ] Tu código debe estar en GitHub (repositorio público o privado)
- [ ] Branch principal: `main` o `master`

### 3. **Google Cloud SDK** (opcional, para control manual)
```bash
# Descargar desde: https://cloud.google.com/sdk/docs/install
# No es obligatorio si usas Cloud Console
```

---

## ✅ PASO 1: CREAR PROYECTO EN GCP

### 1.1 Ir a Google Cloud Console
- URL: https://console.cloud.google.com
- Inicia sesión con tu cuenta de Google

### 1.2 Crear nuevo proyecto
```
1. Click en selector de proyecto (arriba a la izquierda)
2. Click en "NUEVO PROYECTO"
3. Nombre: "mil-ricuras-negocio" (o tu nombre)
4. Click en "CREAR"
5. Esperar a que se cree (1-2 minutos)
6. Seleccionar el proyecto
```

### 1.3 Habilitar APIs necesarias
```
1. Ir a: APIs y servicios → Biblioteca
2. Buscar y habilitar:
   - Cloud Run API
   - Cloud Build API
   - Cloud Logging API
3. Hacer clic en "HABILITAR" en cada una
```

---

## ✅ PASO 2: CONECTAR GITHUB A GCP

### 2.1 Crear archivo `.gcloudignore` (opcional)
```
# En raíz del proyecto mi-negocio-web/
node_modules/
.git/
*.pyc
__pycache__/
.pytest_cache/
venv/
ENV/
```

### 2.2 Preparar GitHub
```bash
# En tu máquina local
cd c:\Users\Usuario\Desktop\new_code\mi-negocio-web

# Agregar todos los archivos
git add .

# Hacer commit
git commit -m "Preparar para despliegue en GCP Cloud Run"

# Hacer push a GitHub
git push origin main
```

### 2.3 Conectar repositorio en GCP
```
1. En Cloud Console: Click en "Cloud Build"
2. Click en "CONECTAR REPOSITORIO"
3. Seleccionar: "GitHub" (segunda vez)
4. Autorizador → Click en "AUTORIZAR"
5. Seleccionar tu repositorio "new_code"
6. Click en "CONECTAR"
```

---

## ✅ PASO 3: CONFIGURAR CLOUD RUN

### 3.1 Crear servicio en Cloud Run
```
1. Ir a: Cloud Run
2. Click en "CREAR SERVICIO"
3. Llenar formulario:
   - Nombre del servicio: "mil-ricuras"
   - Región: "us-central1" (más barato y rápido)
   - Permitir tráfico no autenticado: SÍ
   - Configuración avanzada →
     * Memoria: 512 MB (suficiente)
     * CPU: 1 (suficiente)
     * Timeout: 300 segundos
     * Concurrencia máxima: 100
```

### 3.2 Configurar desde código fuente
```
1. Seleccionar: "Desde repositorio fuente"
2. Seleccionar GitHub como fuente
3. Conectar repositorio (si no está conectado)
4. Seleccionar: new_code/mi-negocio-web
5. Branch: main
6. Build type: Dockerfile
7. Dockerfile path: ./Dockerfile (por defecto)
8. Click en "CREAR"
```

---

## ✅ PASO 4: VARIABLES DE ENTORNO (Producción)

En Cloud Run → Editar Servicio → Variables de entorno:

```
FLASK_ENV=production
FLASK_DEBUG=0
SECRET_KEY=tu-clave-secreta-super-segura-aqui
```

---

## 🎯 RESULTADO

Después de 3-5 minutos verás:

```
✅ Servicio creado
✅ URL en vivo: https://mil-ricuras-XXXXX.a.run.app
✅ HTTPS automático
✅ Auto-escalado disponible
```

---

## 🔄 PRÓXIMOS DEPLOYS (AUTOMÁTICO)

Cada vez que hagas:
```bash
git push origin main
```

Cloud Run automáticamente:
1. Detecta el push
2. Construye el contenedor
3. Despliega la nueva versión
4. ¡Sin downtime!

---

## 💰 COSTOS

| Item | Precio |
|---|---|
| Primeros 2M requests/mes | GRATIS |
| Siguiente requests | $0.40 / 1M |
| CPU (si se usa) | $0.0000417/vCPU-segundo |
| Memoria | Incluida |

**Para un pequeño negocio: ~$5-20/mes (si hay tráfico)**

---

## 🆘 TROUBLESHOOTING

### Problema: "Service returned an error"
**Solución:**
```bash
# Revisar logs en Cloud Console
Cloud Run → Seleccionar servicio → Logs
```

### Problema: "Build failed"
**Razones comunes:**
- [ ] Dockerfile tiene errores
- [ ] `requirements.txt` falta
- [ ] Puerto no es 8080

**Solución:**
```bash
# Revisar logs de build
Cloud Build → Seleccionar build → Logs
```

### Problema: "Port is already in use"
**Solución:**
- El Dockerfile debe usar puerto 8080
- Verificar: `ENV PORT=8080` en Dockerfile

---

## 📊 MONITOREO

En Cloud Console puedes ver:
- 📈 Tráfico en tiempo real
- 🔴 Errores y logs
- ⏱️ Latencia promedio
- 💾 Uso de memoria

---

## 🔐 DOMINIO PERSONALIZADO (Opcional)

Para tener `www.milricuras.com` en lugar de `.run.app`:

```
1. Cloud Run → Servicio → Añadir dominio personalizado
2. Verificar propiedad del dominio
3. Agregar registros DNS
4. Esperar 5-30 minutos
```

---

## ✅ CHECKLIST FINAL

- [ ] Proyecto GCP creado
- [ ] APIs habilitadas
- [ ] GitHub conectado
- [ ] Dockerfile presente
- [ ] requirements.txt actualizado
- [ ] .dockerignore creado
- [ ] Push a GitHub hecho
- [ ] Cloud Run servicio creado
- [ ] URL en vivo accesible
- [ ] HTTPS funcionando
- [ ] Logs sin errores

---

## 🎉 ¡LISTO!

Tu app está en vivo en:
```
https://mil-ricuras-XXXXX.a.run.app
```

Cada push a GitHub = nuevo deploy automático ✨

¿Necesitas ayuda? Checa los logs en Cloud Console.
