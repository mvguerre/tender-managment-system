# 🚀 Guía de Despliegue en Render

## 📋 Requisitos Previos

1. **Cuenta en Render**: [render.com](https://render.com)
2. **Cuenta en Supabase**: [supabase.com](https://supabase.com)
3. **Repositorio Git**: Código subido a GitHub/GitLab

## 🔧 Configuración de Supabase

### 1. Crear Proyecto en Supabase
1. Ve a [supabase.com](https://supabase.com)
2. Crea un nuevo proyecto
3. Anota tu `SUPABASE_URL` y `SUPABASE_KEY`

### 2. Configurar Base de Datos
1. Ve a la sección SQL Editor en Supabase
2. Ejecuta el script `database_setup_v2.sql` para crear las tablas

## 🚀 Despliegue en Render

### Opción 1: Despliegue Automático (Recomendado)

1. **Conectar Repositorio**:
   - Ve a [render.com](https://render.com)
   - Haz clic en "New +" → "Web Service"
   - Conecta tu repositorio de GitHub/GitLab

2. **Configurar Servicio**:
   - **Name**: `tender-management-system`
   - **Environment**: `Python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

3. **Configurar Variables de Entorno**:
   - Ve a la sección "Environment Variables"
   - Agrega:
     ```
     SUPABASE_URL=tu_url_de_supabase
     SUPABASE_KEY=tu_key_de_supabase
     ```

4. **Desplegar**:
   - Haz clic en "Create Web Service"
   - Render construirá y desplegará automáticamente

### Opción 2: Despliegue Manual

1. **Subir Código**:
   ```bash
   git add .
   git commit -m "Prepare for deployment"
   git push origin main
   ```

2. **Crear Servicio en Render**:
   - Sigue los pasos de la Opción 1
   - Render detectará automáticamente la configuración

## 🔍 Verificar Despliegue

1. **Revisar Logs**: En Render, ve a la sección "Logs"
2. **Probar Aplicación**: Visita la URL proporcionada por Render
3. **Sincronizar Datos**: Ve a `/sync` y haz clic en "Iniciar Sincronización"

## 🛠️ Solución de Problemas

### Error: "Module not found"
- Verifica que `requirements.txt` incluya todas las dependencias
- Revisa los logs de construcción en Render

### Error: "SUPABASE_URL not configured"
- Verifica que las variables de entorno estén configuradas correctamente
- Reinicia el servicio después de cambiar variables

### Error: "Database connection failed"
- Verifica que las credenciales de Supabase sean correctas
- Asegúrate de que las tablas estén creadas

## 📝 Notas Importantes

- **Plan Gratuito**: Render tiene límites en el plan gratuito
- **Variables de Entorno**: Nunca subas credenciales al repositorio
- **Logs**: Usa los logs de Render para debugging
- **HTTPS**: Render proporciona HTTPS automáticamente

## 🔗 URLs Útiles

- **Render Dashboard**: [dashboard.render.com](https://dashboard.render.com)
- **Supabase Dashboard**: [app.supabase.com](https://app.supabase.com)
- **Documentación Render**: [render.com/docs](https://render.com/docs)
