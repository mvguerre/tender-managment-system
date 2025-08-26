# 🚀 Guía de Configuración Rápida

## ⚡ Configuración en 5 minutos

### 1. Instalar Dependencias
```bash
pip install -r requirements.txt
```

### 2. Configurar Supabase

#### Crear Proyecto en Supabase
1. Ve a [supabase.com](https://supabase.com)
2. Crea una nueva cuenta o inicia sesión
3. Crea un nuevo proyecto
4. Anota tu URL y API Key

#### Configurar Base de Datos
1. Ve al SQL Editor en tu proyecto de Supabase
2. Copia y pega el contenido de `database_setup.sql`
3. Ejecuta el script

### 3. Configurar Variables de Entorno
```bash
cp env.example .env
```

Edita el archivo `.env`:
```env
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_KEY=tu-clave-anonima-aqui
```

### 4. Ejecutar la Aplicación
```bash
python main.py
```

### 5. Abrir en el Navegador
Ve a: http://localhost:8000

## 🧪 Probar el Sistema

### Demo con Datos Simulados
```bash
python demo.py
```

### Verificar Instalación
```bash
python test_app.py
```

## 📊 Funcionalidades Disponibles

### Dashboard Principal
- Estadísticas generales del sistema
- Resumen de licitaciones y márgenes
- Acceso rápido a todas las funciones

### Gestión de Licitaciones
- Lista completa de licitaciones
- Detalle de cada licitación con productos
- Cálculo automático de márgenes

### Catálogo de Productos
- Lista de todos los productos
- Análisis de rentabilidad por producto
- Información de precios y costos

### Sincronización de Datos
- Carga automática desde endpoints externos
- Validación de datos
- Actualización de la base de datos

## 🔧 Solución de Problemas

### Error: "SUPABASE_URL y SUPABASE_KEY deben estar configurados"
- Verifica que el archivo `.env` existe
- Asegúrate de que las credenciales sean correctas
- Reinicia la aplicación después de cambiar las variables

### Error: "Tabla no encontrada"
- Ejecuta el script `database_setup.sql` en Supabase
- Verifica que las tablas se crearon correctamente

### Error de Dependencias
- Ejecuta: `pip install -r requirements.txt`
- Verifica que tienes Python 3.8 o superior

## 📱 Características de la Interfaz

- **Responsive**: Funciona en móviles y desktop
- **Moderno**: Diseño con Bootstrap 5
- **Intuitivo**: Navegación clara y fácil
- **Rápido**: Carga optimizada

## 🔗 Endpoints de la API

### Web Interface
- `GET /` - Dashboard principal
- `GET /tenders` - Lista de licitaciones
- `GET /tenders/{id}` - Detalle de licitación
- `GET /products` - Lista de productos
- `GET /sync` - Sincronización de datos

### API REST
- `GET /api/tenders` - Obtener licitaciones
- `GET /api/tenders/{id}` - Obtener licitación específica
- `GET /api/products` - Obtener productos
- `GET /api/tenders/{id}/products` - Productos de licitación
- `POST /api/sync` - Sincronizar datos

## 🎯 Próximos Pasos

1. **Personalizar**: Modifica los estilos en `templates/base.html`
2. **Extender**: Agrega nuevas funcionalidades en `main.py`
3. **Desplegar**: Configura para producción
4. **Integrar**: Conecta con otros sistemas

## 📞 Soporte

Si tienes problemas:
1. Revisa esta guía
2. Ejecuta `python test_app.py`
3. Verifica los logs de la aplicación
4. Consulta la documentación completa en `README.md`

---

**¡El sistema está listo para usar! 🎉**
