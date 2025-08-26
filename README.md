# 🏢 Sistema de Gestión de Licitaciones Internas

Un sistema moderno y eficiente para gestionar licitaciones públicas, productos y márgenes comerciales. Desarrollado con Python, FastAPI y Supabase.

## 🎯 Características Principales

### ✅ Funcionalidades Implementadas

- **📊 Dashboard Principal**: Vista general con estadísticas y métricas clave
- **📋 Gestión de Licitaciones**: Lista completa con resúmenes financieros
- **📦 Catálogo de Productos**: Información detallada con márgenes y rentabilidad
- **🔄 Sincronización de Datos**: Carga automática desde endpoints externos
- **📈 Análisis de Márgenes**: Cálculos automáticos de rentabilidad por licitación
- **🎨 Interfaz Moderna**: Diseño responsive con Bootstrap 5 y Font Awesome
- **🔌 API REST**: Endpoints para integración programática

### 🧠 Reglas de Negocio

- ✅ Validación de precios (venta > costo)
- ✅ Cálculo automático de márgenes
- ✅ Control de cantidades positivas
- ✅ Relaciones entre entidades validadas
- ✅ Manejo de errores robusto

## 🚀 Tecnologías Utilizadas

- **Backend**: Python 3.8+, FastAPI
- **Base de Datos**: Supabase (PostgreSQL)
- **Frontend**: HTML5, Bootstrap 5, JavaScript
- **Iconos**: Font Awesome 6
- **Validación**: Pydantic
- **HTTP Client**: Requests

## 📋 Requisitos Previos

- Python 3.8 o superior
- Cuenta en Supabase
- Conexión a internet para sincronización de datos

## ⚙️ Instalación y Configuración

### 1. Clonar el Repositorio

```bash
git clone <repository-url>
cd tender-management-system
```

### 2. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar Variables de Entorno

Copiar el archivo de ejemplo y configurar las credenciales de Supabase:

```bash
cp env.example .env
```

Editar `.env` con tus credenciales de Supabase:

```env
SUPABASE_URL=tu_url_de_supabase
SUPABASE_KEY=tu_clave_anonima_de_supabase
```

### 4. Configurar Base de Datos en Supabase

Crear las siguientes tablas en el SQL Editor de Supabase:

```sql
-- Tabla de productos
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    sku VARCHAR(100) NOT NULL,
    sale_price DECIMAL(10,2) NOT NULL,
    cost_price DECIMAL(10,2) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de licitaciones
CREATE TABLE tenders (
    id INTEGER PRIMARY KEY,
    client VARCHAR(255) NOT NULL,
    award_date TIMESTAMP NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de órdenes (relación entre licitaciones y productos)
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    tender_id INTEGER REFERENCES tenders(id),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Índices para mejorar rendimiento
CREATE INDEX idx_orders_tender_id ON orders(tender_id);
CREATE INDEX idx_orders_product_id ON orders(product_id);
```

### 5. Ejecutar la Aplicación

```bash
python main.py
```

La aplicación estará disponible en: `http://localhost:8000`

## 📊 Estructura del Proyecto

```
tender-management-system/
├── main.py              # Aplicación principal FastAPI
├── models.py            # Modelos de datos Pydantic
├── database.py          # Gestión de base de datos Supabase
├── data_loader.py       # Carga de datos desde endpoints externos
├── requirements.txt     # Dependencias de Python
├── env.example          # Variables de entorno de ejemplo
├── README.md           # Documentación
└── templates/          # Plantillas HTML
    ├── base.html       # Plantilla base
    ├── index.html      # Página principal
    ├── tenders.html    # Lista de licitaciones
    ├── tender_detail.html # Detalle de licitación
    ├── products.html   # Lista de productos
    ├── sync.html       # Sincronización de datos
    └── error.html      # Página de errores
```

## 🔗 Endpoints de la API

### Web Interface
- `GET /` - Dashboard principal
- `GET /tenders` - Lista de licitaciones
- `GET /tenders/{id}` - Detalle de licitación
- `GET /products` - Lista de productos
- `GET /sync` - Página de sincronización

### API REST
- `GET /api/tenders` - Obtener todas las licitaciones
- `GET /api/tenders/{id}` - Obtener licitación específica
- `GET /api/products` - Obtener todos los productos
- `GET /api/tenders/{id}/products` - Productos de una licitación
- `POST /api/sync` - Sincronizar datos externos

## 📈 Funcionalidades de Análisis

### Dashboard Principal
- Total de licitaciones registradas
- Número de productos en catálogo
- Margen total generado
- Ingresos totales

### Análisis por Licitación
- Resumen financiero completo
- Detalle de productos comprometidos
- Cálculo de márgenes por producto
- Porcentaje de rentabilidad

### Análisis de Productos
- Margen unitario por producto
- Porcentaje de rentabilidad
- Identificación de productos no rentables
- Estadísticas de rentabilidad

## 🔄 Sincronización de Datos

El sistema puede sincronizar datos desde los siguientes endpoints:

- **Licitaciones**: `https://kaiken.up.railway.app/webhook/tender-sample`
- **Productos**: `https://kaiken.up.railway.app/webhook/product-sample`
- **Órdenes**: `https://kaiken.up.railway.app/webhook/order-sample`

### Proceso de Sincronización
1. Descarga datos desde endpoints externos
2. Valida integridad y reglas de negocio
3. Inserta/actualiza registros en Supabase
4. Mantiene consistencia de relaciones

## 🎨 Características de la Interfaz

- **Diseño Responsive**: Adaptable a dispositivos móviles y desktop
- **Navegación Intuitiva**: Menú de navegación claro y accesible
- **Indicadores Visuales**: Badges de colores para márgenes y estados
- **Tablas Interactivas**: Ordenamiento y filtrado de datos
- **Feedback Visual**: Progreso de sincronización y mensajes de estado

## 🔧 Personalización

### Modificar Estilos
Los estilos están definidos en `templates/base.html` y pueden ser personalizados modificando las clases CSS.

### Agregar Validaciones
Las validaciones de negocio están en `models.py` usando Pydantic validators.

### Extender Funcionalidades
La arquitectura modular permite agregar fácilmente nuevas funcionalidades:
- Nuevos endpoints en `main.py`
- Nuevos modelos en `models.py`
- Nuevas consultas en `database.py`

## 🚨 Manejo de Errores

El sistema incluye manejo robusto de errores:
- Validación de datos de entrada
- Manejo de errores de base de datos
- Páginas de error personalizadas
- Logging de errores para debugging

## 📝 Licencia

Este proyecto es parte del desafío técnico "Mini Sistema de Gestión de Licitaciones Internas".

## 🤝 Contribución

Para contribuir al proyecto:
1. Fork el repositorio
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📞 Soporte

Para soporte técnico o preguntas sobre el sistema, contacta al equipo de desarrollo.

---

**Desarrollado con ❤️ usando tecnologías modernas para agilizar la gestión de licitaciones públicas.**
