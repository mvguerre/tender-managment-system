# ⚡ Despliegue Rápido en Render

## 🚀 Pasos para Desplegar

### 1. Preparar Repositorio
```bash
# Asegúrate de que todos los archivos estén en Git
git add .
git commit -m "Prepare for Render deployment"
git push origin main
```

### 2. Crear Proyecto en Supabase
1. Ve a [supabase.com](https://supabase.com)
2. Crea un nuevo proyecto
3. Ve a **Settings → API** y copia:
   - **Project URL** (SUPABASE_URL)
   - **anon public** key (SUPABASE_KEY)

### 3. Configurar Base de Datos
1. En Supabase, ve a **SQL Editor**
2. Copia y ejecuta el contenido de `database_setup_v2.sql`
3. Haz clic en **Run**

### 4. Desplegar en Render
1. Ve a [render.com](https://render.com)
2. Haz clic en **"New +" → "Web Service"**
3. Conecta tu repositorio de GitHub/GitLab
4. Configura:
   - **Name**: `tender-management-system`
   - **Environment**: `Python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python start.py`

### 5. Configurar Variables de Entorno
En Render, ve a **Environment Variables** y agrega:
```
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_KEY=tu-anon-key-aqui
```

### 6. Desplegar
- Haz clic en **"Create Web Service"**
- Espera a que termine el build (5-10 minutos)
- Tu app estará disponible en: `https://tu-app.onrender.com`

## 🔍 Verificar Despliegue

1. **Visita tu URL**: `https://tu-app.onrender.com`
2. **Sincroniza datos**: Ve a `/sync` y haz clic en "Iniciar Sincronización"
3. **Verifica funcionalidad**: Navega por las diferentes secciones

## 🛠️ Solución de Problemas

### Error: "Build failed"
- Revisa los logs en Render
- Verifica que `requirements.txt` esté correcto

### Error: "SUPABASE_URL not configured"
- Verifica las variables de entorno en Render
- Reinicia el servicio después de cambiar variables

### Error: "Database connection failed"
- Verifica las credenciales de Supabase
- Asegúrate de que las tablas estén creadas

## 📞 Soporte

Si tienes problemas:
1. Revisa los logs en Render
2. Verifica la configuración de Supabase
3. Consulta `DEPLOYMENT.md` para más detalles

---

**¡Tu Sistema de Gestión de Licitaciones estará funcionando en la nube!** 🎉
