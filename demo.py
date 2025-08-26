#!/usr/bin/env python3
"""
Demo script for the Tender Management System
This script demonstrates the system functionality with mock data
"""

from datetime import datetime
from decimal import Decimal
from models import Product, Tender, Order, TenderSummary, ProductDetail

def create_mock_data():
    """Create mock data for demonstration"""
    print("🎭 Creating mock data...")
    
    # Create mock products
    products = [
        Product(
            id=1,
            name="Laptop Dell Inspiron 15",
            sku="LAP001",
            sale_price=Decimal("899.99"),
            cost_price=Decimal("650.00")
        ),
        Product(
            id=2,
            name="Mouse Inalámbrico Logitech",
            sku="MOU001",
            sale_price=Decimal("25.99"),
            cost_price=Decimal("15.50")
        ),
        Product(
            id=3,
            name="Teclado Mecánico RGB",
            sku="KEY001",
            sale_price=Decimal("89.99"),
            cost_price=Decimal("55.00")
        ),
        Product(
            id=4,
            name="Monitor 24\" Full HD",
            sku="MON001",
            sale_price=Decimal("199.99"),
            cost_price=Decimal("140.00")
        ),
        Product(
            id=5,
            name="Impresora Láser HP",
            sku="PRN001",
            sale_price=Decimal("299.99"),
            cost_price=Decimal("220.00")
        )
    ]
    
    # Create mock tenders
    tenders = [
        Tender(
            id=1,
            client="Ministerio de Educación",
            award_date=datetime(2024, 1, 15, 10, 0, 0),
            description="Equipamiento para laboratorio de computación"
        ),
        Tender(
            id=2,
            client="Hospital Regional",
            award_date=datetime(2024, 2, 20, 14, 30, 0),
            description="Equipos de oficina para nueva sede"
        ),
        Tender(
            id=3,
            client="Municipalidad de Santiago",
            award_date=datetime(2024, 3, 10, 9, 15, 0),
            description="Insumos tecnológicos para dependencias municipales"
        )
    ]
    
    # Create mock orders
    orders = [
        Order(id=1, tender_id=1, product_id=1, quantity=15),
        Order(id=2, tender_id=1, product_id=2, quantity=30),
        Order(id=3, tender_id=1, product_id=3, quantity=15),
        Order(id=4, tender_id=2, product_id=4, quantity=8),
        Order(id=5, tender_id=2, product_id=5, quantity=3),
        Order(id=6, tender_id=3, product_id=2, quantity=50),
        Order(id=7, tender_id=3, product_id=3, quantity=25)
    ]
    
    print(f"✅ Created {len(products)} products")
    print(f"✅ Created {len(tenders)} tenders")
    print(f"✅ Created {len(orders)} orders")
    
    return products, tenders, orders

def calculate_tender_summary(tender, orders, products):
    """Calculate tender summary with margins"""
    # Create products dictionary for quick access
    products_dict = {p.id: p for p in products}
    
    # Filter orders for this tender
    tender_orders = [o for o in orders if o.tender_id == tender.id]
    
    if not tender_orders:
        return TenderSummary(
            tender=tender,
            orders=[],
            products=[],
            total_margin=Decimal('0'),
            total_revenue=Decimal('0'),
            total_cost=Decimal('0'),
            order_count=0
        )
    
    # Calculate totals
    total_revenue = Decimal('0')
    total_cost = Decimal('0')
    tender_products = []
    
    for order in tender_orders:
        if order.product_id in products_dict:
            product = products_dict[order.product_id]
            tender_products.append(product)
            total_revenue += product.sale_price * order.quantity
            total_cost += product.cost_price * order.quantity
    
    total_margin = total_revenue - total_cost
    
    return TenderSummary(
        tender=tender,
        orders=tender_orders,
        products=tender_products,
        total_margin=total_margin,
        total_revenue=total_revenue,
        total_cost=total_cost,
        order_count=len(tender_orders)
    )

def calculate_product_details(tender_id, orders, products):
    """Calculate product details for a tender"""
    products_dict = {p.id: p for p in products}
    tender_orders = [o for o in orders if o.tender_id == tender_id]
    
    product_details = []
    for order in tender_orders:
        if order.product_id in products_dict:
            product = products_dict[order.product_id]
            total_revenue = product.sale_price * order.quantity
            total_cost = product.cost_price * order.quantity
            margin = total_revenue - total_cost
            margin_percentage = (margin / total_revenue * 100) if total_revenue > 0 else Decimal('0')
            
            product_details.append(ProductDetail(
                product=product,
                quantity=order.quantity,
                total_revenue=total_revenue,
                total_cost=total_cost,
                margin=margin,
                margin_percentage=margin_percentage
            ))
    
    return product_details

def display_dashboard(products, tenders, orders):
    """Display dashboard statistics"""
    print("\n" + "="*60)
    print("📊 DASHBOARD - SISTEMA DE GESTIÓN DE LICITACIONES")
    print("="*60)
    
    # Calculate total statistics
    total_margin = Decimal('0')
    total_revenue = Decimal('0')
    total_cost = Decimal('0')
    
    for tender in tenders:
        summary = calculate_tender_summary(tender, orders, products)
        total_margin += summary.total_margin
        total_revenue += summary.total_revenue
        total_cost += summary.total_cost
    
    print(f"📋 Total Licitaciones: {len(tenders)}")
    print(f"📦 Total Productos: {len(products)}")
    print(f"💰 Ingresos Totales: ${total_revenue:,.2f}")
    print(f"💵 Margen Total: ${total_margin:,.2f}")
    print(f"📈 Margen Promedio: {(total_margin/total_revenue*100):.1f}%" if total_revenue > 0 else "0%")

def display_tenders_list(products, tenders, orders):
    """Display tenders list with summaries"""
    print("\n" + "="*80)
    print("📋 LISTA DE LICITACIONES")
    print("="*80)
    print(f"{'ID':<3} {'Cliente':<25} {'Fecha':<12} {'Productos':<10} {'Ingresos':<12} {'Margen':<12} {'Margen%':<8}")
    print("-"*80)
    
    for tender in tenders:
        summary = calculate_tender_summary(tender, orders, products)
        margin_pct = (summary.total_margin / summary.total_revenue * 100) if summary.total_revenue > 0 else 0
        
        print(f"{tender.id:<3} {tender.client:<25} {tender.award_date.strftime('%d/%m/%Y'):<12} "
              f"{summary.order_count:<10} ${summary.total_revenue:<11,.0f} ${summary.total_margin:<11,.0f} "
              f"{margin_pct:<7.1f}%")

def display_tender_detail(tender_id, products, tenders, orders):
    """Display detailed information for a specific tender"""
    tender = next((t for t in tenders if t.id == tender_id), None)
    if not tender:
        print(f"❌ Licitación {tender_id} no encontrada")
        return
    
    summary = calculate_tender_summary(tender, orders, products)
    product_details = calculate_product_details(tender_id, orders, products)
    
    print(f"\n" + "="*80)
    print(f"📋 DETALLE DE LICITACIÓN #{tender.id}")
    print("="*80)
    print(f"Cliente: {tender.client}")
    print(f"Fecha: {tender.award_date.strftime('%d/%m/%Y %H:%M')}")
    print(f"Descripción: {tender.description or 'Sin descripción'}")
    print(f"Productos: {summary.order_count}")
    print(f"Ingresos: ${summary.total_revenue:,.2f}")
    print(f"Costos: ${summary.total_cost:,.2f}")
    print(f"Margen: ${summary.total_margin:,.2f}")
    
    margin_pct = (summary.total_margin / summary.total_revenue * 100) if summary.total_revenue > 0 else 0
    print(f"Margen %: {margin_pct:.1f}%")
    
    if product_details:
        print(f"\n📦 DETALLE DE PRODUCTOS:")
        print("-"*80)
        print(f"{'Producto':<25} {'SKU':<10} {'Cant.':<6} {'Precio':<8} {'Costo':<8} {'Ingresos':<10} {'Margen':<10}")
        print("-"*80)
        
        for detail in product_details:
            print(f"{detail.product.name:<25} {detail.product.sku:<10} {detail.quantity:<6} "
                  f"${detail.product.sale_price:<7,.0f} ${detail.product.cost_price:<7,.0f} "
                  f"${detail.total_revenue:<9,.0f} ${detail.margin:<9,.0f}")

def display_products_list(products):
    """Display products list with margins"""
    print("\n" + "="*80)
    print("📦 CATÁLOGO DE PRODUCTOS")
    print("="*80)
    print(f"{'ID':<3} {'Producto':<25} {'SKU':<10} {'Precio':<8} {'Costo':<8} {'Margen':<8} {'Margen%':<8}")
    print("-"*80)
    
    for product in products:
        unit_margin = product.sale_price - product.cost_price
        margin_pct = (unit_margin / product.sale_price * 100) if product.sale_price > 0 else 0
        
        print(f"{product.id:<3} {product.name:<25} {product.sku:<10} "
              f"${product.sale_price:<7,.0f} ${product.cost_price:<7,.0f} "
              f"${unit_margin:<7,.0f} {margin_pct:<7.1f}%")

def main():
    """Run the demo"""
    print("🎭 DEMO - SISTEMA DE GESTIÓN DE LICITACIONES")
    print("="*60)
    
    # Create mock data
    products, tenders, orders = create_mock_data()
    
    # Display dashboard
    display_dashboard(products, tenders, orders)
    
    # Display tenders list
    display_tenders_list(products, tenders, orders)
    
    # Display products list
    display_products_list(products)
    
    # Display detailed view of first tender
    if tenders:
        display_tender_detail(1, products, tenders, orders)
    
    print("\n" + "="*60)
    print("🎉 DEMO COMPLETADO")
    print("="*60)
    print("Este demo muestra la funcionalidad del sistema con datos simulados.")
    print("Para usar el sistema completo:")
    print("1. Configure Supabase y las variables de entorno")
    print("2. Ejecute: python main.py")
    print("3. Abra http://localhost:8000 en su navegador")

if __name__ == "__main__":
    main()
