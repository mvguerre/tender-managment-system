-- =====================================================
-- Script de Configuración de Base de Datos
-- Sistema de Gestión de Licitaciones Internas
-- =====================================================

-- Crear tabla de productos
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    sku VARCHAR(100) NOT NULL UNIQUE,
    sale_price DECIMAL(10,2) NOT NULL CHECK (sale_price > 0),
    cost_price DECIMAL(10,2) NOT NULL CHECK (cost_price >= 0),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Crear tabla de licitaciones
CREATE TABLE IF NOT EXISTS tenders (
    id INTEGER PRIMARY KEY,
    client VARCHAR(255) NOT NULL,
    award_date TIMESTAMP NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Crear tabla de órdenes (relación entre licitaciones y productos)
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    tender_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    
    -- Claves foráneas
    FOREIGN KEY (tender_id) REFERENCES tenders(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE,
    
    -- Restricción única para evitar duplicados
    UNIQUE(tender_id, product_id)
);

-- Crear índices para mejorar rendimiento
CREATE INDEX IF NOT EXISTS idx_orders_tender_id ON orders(tender_id);
CREATE INDEX IF NOT EXISTS idx_orders_product_id ON orders(product_id);
CREATE INDEX IF NOT EXISTS idx_products_sku ON products(sku);
CREATE INDEX IF NOT EXISTS idx_tenders_client ON tenders(client);
CREATE INDEX IF NOT EXISTS idx_tenders_award_date ON tenders(award_date);

-- Crear función para actualizar timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Crear triggers para actualizar timestamps automáticamente
CREATE TRIGGER update_products_updated_at 
    BEFORE UPDATE ON products 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_tenders_updated_at 
    BEFORE UPDATE ON tenders 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_orders_updated_at 
    BEFORE UPDATE ON orders 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Crear vista para resumen de licitaciones
CREATE OR REPLACE VIEW tender_summary AS
SELECT 
    t.id,
    t.client,
    t.award_date,
    t.description,
    COUNT(o.id) as order_count,
    SUM(p.sale_price * o.quantity) as total_revenue,
    SUM(p.cost_price * o.quantity) as total_cost,
    SUM((p.sale_price - p.cost_price) * o.quantity) as total_margin,
    CASE 
        WHEN SUM(p.sale_price * o.quantity) > 0 
        THEN (SUM((p.sale_price - p.cost_price) * o.quantity) / SUM(p.sale_price * o.quantity)) * 100
        ELSE 0 
    END as margin_percentage
FROM tenders t
LEFT JOIN orders o ON t.id = o.tender_id
LEFT JOIN products p ON o.product_id = p.id
GROUP BY t.id, t.client, t.award_date, t.description;

-- Crear vista para detalles de productos por licitación
CREATE OR REPLACE VIEW product_details_by_tender AS
SELECT 
    t.id as tender_id,
    t.client,
    p.id as product_id,
    p.name as product_name,
    p.sku,
    o.quantity,
    p.sale_price,
    p.cost_price,
    (p.sale_price * o.quantity) as total_revenue,
    (p.cost_price * o.quantity) as total_cost,
    ((p.sale_price - p.cost_price) * o.quantity) as margin,
    CASE 
        WHEN p.sale_price > 0 
        THEN ((p.sale_price - p.cost_price) / p.sale_price) * 100
        ELSE 0 
    END as margin_percentage
FROM tenders t
JOIN orders o ON t.id = o.tender_id
JOIN products p ON o.product_id = p.id;

-- Insertar datos de ejemplo (opcional)
-- Descomenta las siguientes líneas si quieres insertar datos de prueba

/*
INSERT INTO products (id, name, sku, sale_price, cost_price) VALUES
(1, 'Laptop Dell Inspiron', 'LAP001', 899.99, 650.00),
(2, 'Mouse Inalámbrico', 'MOU001', 25.99, 15.50),
(3, 'Teclado Mecánico', 'KEY001', 89.99, 55.00),
(4, 'Monitor 24"', 'MON001', 199.99, 140.00),
(5, 'Impresora Láser', 'PRN001', 299.99, 220.00);

INSERT INTO tenders (id, client, award_date, description) VALUES
(1, 'Ministerio de Educación', '2024-01-15 10:00:00', 'Equipamiento para laboratorio de computación'),
(2, 'Hospital Regional', '2024-02-20 14:30:00', 'Equipos de oficina para nueva sede'),
(3, 'Municipalidad de Santiago', '2024-03-10 09:15:00', 'Insumos tecnológicos para dependencias municipales');

INSERT INTO orders (id, tender_id, product_id, quantity) VALUES
(1, 1, 1, 15),
(2, 1, 2, 30),
(3, 1, 3, 15),
(4, 2, 4, 8),
(5, 2, 5, 3),
(6, 3, 2, 50),
(7, 3, 3, 25);
*/

-- Comentarios sobre la estructura
COMMENT ON TABLE products IS 'Catálogo de productos disponibles para licitaciones';
COMMENT ON TABLE tenders IS 'Licitaciones públicas adjudicadas';
COMMENT ON TABLE orders IS 'Detalle de productos adjudicados por licitación';
COMMENT ON VIEW tender_summary IS 'Vista resumen de licitaciones con cálculos financieros';
COMMENT ON VIEW product_details_by_tender IS 'Vista detallada de productos por licitación';

-- Verificar que las tablas se crearon correctamente
SELECT 'Tablas creadas exitosamente' as status;
SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' AND table_type = 'BASE TABLE';
