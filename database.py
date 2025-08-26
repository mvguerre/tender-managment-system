import os
from typing import List, Optional
from decimal import Decimal
from supabase import create_client, Client
from dotenv import load_dotenv
from models import Product, Tender, Order, TenderSummary, ProductDetail
from datetime import datetime

load_dotenv()

class DatabaseManager:
    def __init__(self):
        supabase_url = os.getenv("SUPABASE_URL")
        supabase_key = os.getenv("SUPABASE_KEY")
        
        if not supabase_url or not supabase_key:
            raise ValueError("SUPABASE_URL y SUPABASE_KEY deben estar configurados en el archivo .env")
        
        self.supabase: Client = create_client(supabase_url, supabase_key)
    
    async def create_tables(self):
        """Crear las tablas en Supabase si no existen"""
        # Nota: En Supabase, las tablas se crean desde el dashboard SQL editor
        # Este método es para verificar que las tablas existen
        try:
            # Verificar que las tablas existen
            self.supabase.table('products').select('id').limit(1).execute()
            self.supabase.table('tenders').select('id').limit(1).execute()
            self.supabase.table('orders').select('id').limit(1).execute()
            return True
        except Exception as e:
            print(f"Error verificando tablas: {e}")
            return False
    
    def _serialize_model(self, model):
        """Serializar un modelo Pydantic para Supabase"""
        data = model.model_dump()
        # Convertir Decimal a float para JSON serialization
        for key, value in data.items():
            if isinstance(value, Decimal):
                data[key] = float(value)
            elif isinstance(value, datetime):
                data[key] = value.isoformat()
        return data
    
    async def insert_products(self, products: List[Product]) -> bool:
        """Insertar productos en la base de datos"""
        try:
            products_data = [self._serialize_model(product) for product in products]
            result = self.supabase.table('products').upsert(products_data).execute()
            return True
        except Exception as e:
            print(f"Error insertando productos: {e}")
            return False
    
    async def insert_tenders(self, tenders: List[Tender]) -> bool:
        """Insertar licitaciones en la base de datos"""
        try:
            tenders_data = [self._serialize_model(tender) for tender in tenders]
            result = self.supabase.table('tenders').upsert(tenders_data).execute()
            return True
        except Exception as e:
            print(f"Error insertando licitaciones: {e}")
            return False
    
    async def insert_orders(self, orders: List[Order]) -> bool:
        """Insertar órdenes en la base de datos"""
        try:
            orders_data = [self._serialize_model(order) for order in orders]
            result = self.supabase.table('orders').upsert(orders_data).execute()
            return True
        except Exception as e:
            print(f"Error insertando órdenes: {e}")
            return False
    
    async def get_all_tenders(self) -> List[Tender]:
        """Obtener todas las licitaciones"""
        try:
            result = self.supabase.table('tenders').select('*').execute()
            return [Tender(**tender) for tender in result.data]
        except Exception as e:
            print(f"Error obteniendo licitaciones: {e}")
            return []
    
    async def get_tender_summary(self, tender_id: str) -> Optional[TenderSummary]:
        """Obtener resumen completo de una licitación"""
        try:
            # Obtener la licitación
            tender_result = self.supabase.table('tenders').select('*').eq('id', tender_id).execute()
            if not tender_result.data:
                return None
            
            tender = Tender(**tender_result.data[0])
            
            # Obtener las órdenes de la licitación
            orders_result = self.supabase.table('orders').select('*').eq('tender_id', tender_id).execute()
            orders = [Order(**order) for order in orders_result.data]
            
            if not orders:
                return TenderSummary(
                    tender=tender,
                    orders=[],
                    products=[],
                    total_margin=Decimal('0'),
                    total_revenue=Decimal('0'),
                    total_cost=Decimal('0'),
                    order_count=0
                )
            
            # Obtener los productos de las órdenes
            product_ids = [order.product_id for order in orders]
            products_result = self.supabase.table('products').select('*').in_('id', product_ids).execute()
            products = [Product(**product) for product in products_result.data]
            
            # Crear diccionario de productos para acceso rápido
            products_dict = {product.id: product for product in products}
            
            # Calcular totales
            total_revenue = Decimal('0')
            total_cost = Decimal('0')
            
            for order in orders:
                if order.product_id in products_dict:
                    product = products_dict[order.product_id]
                    total_revenue += product.sale_price * order.quantity
                    total_cost += product.cost_price * order.quantity
            
            total_margin = total_revenue - total_cost
            
            return TenderSummary(
                tender=tender,
                orders=orders,
                products=products,
                total_margin=total_margin,
                total_revenue=total_revenue,
                total_cost=total_cost,
                order_count=len(orders)
            )
            
        except Exception as e:
            print(f"Error obteniendo resumen de licitación: {e}")
            return None
    
    async def get_all_products(self) -> List[Product]:
        """Obtener todos los productos"""
        try:
            result = self.supabase.table('products').select('*').execute()
            return [Product(**product) for product in result.data]
        except Exception as e:
            print(f"Error obteniendo productos: {e}")
            return []
    
    async def get_product_details_by_tender(self, tender_id: str) -> List[ProductDetail]:
        """Obtener detalles de productos por licitación"""
        try:
            # Obtener las órdenes de la licitación
            orders_result = self.supabase.table('orders').select('*').eq('tender_id', tender_id).execute()
            orders = [Order(**order) for order in orders_result.data]
            
            if not orders:
                return []
            
            # Obtener los productos
            product_ids = [order.product_id for order in orders]
            products_result = self.supabase.table('products').select('*').in_('id', product_ids).execute()
            products = [Product(**product) for product in products_result.data]
            
            # Crear diccionario de productos
            products_dict = {product.id: product for product in products}
            
            # Crear detalles de productos
            product_details = []
            for order in orders:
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
            
        except Exception as e:
            print(f"Error obteniendo detalles de productos: {e}")
            return []
