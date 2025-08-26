import requests
import json
import re
from typing import List, Dict, Any
from datetime import datetime
from decimal import Decimal
from models import Product, Tender, Order
from database import DatabaseManager


class DataLoader:
    def __init__(self):
        self.base_url = "https://kaiken.up.railway.app/webhook"
        self.db = DatabaseManager()
    
    def _normalize_tender_id(self, tender_id: str) -> str:
        """
        Normalizar el ID de licitación para que coincida con el formato de las licitaciones.
        Convierte '2306267LE24' a '2306-267-LE24'
        """
        # Patrones conocidos de conversión
        patterns = [
            # 2306267LE24 -> 2306-267-LE24
            (r'^(\d{4})(\d{3})([A-Z]{2}\d{2})$', r'\1-\2-\3'),
            # 440435LE25 -> 4404-35-LE25
            (r'^(\d{4})(\d{2})([A-Z]{2}\d{2})$', r'\1-\2-\3'),
            # 57685LR24 -> 5768-5-LR24
            (r'^(\d{4})(\d{1})([A-Z]{2}\d{2})$', r'\1-\2-\3'),
        ]
        
        for pattern, replacement in patterns:
            if re.match(pattern, tender_id):
                return re.sub(pattern, replacement, tender_id)
        
        # Si no coincide con ningún patrón, devolver el original
        return tender_id
    
    async def download_data(self) -> Dict[str, Any]:
        """Descargar todos los datos de los endpoints"""
        try:
            print("🔄 Descargando datos de los endpoints...")
            
            # Descargar productos
            products = await self._download_products()
            print(f"✅ Productos descargados: {len(products)}")
            
            # Descargar licitaciones
            tenders = await self._download_tenders()
            print(f"✅ Licitaciones descargadas: {len(tenders)}")
            
            # Descargar órdenes y filtrar las que tienen licitaciones válidas
            orders = await self._download_orders(tenders)
            print(f"✅ Órdenes descargadas: {len(orders)}")
            
            return {
                "products": products,
                "tenders": tenders,
                "orders": orders,
                "success": True
            }
            
        except Exception as e:
            print(f"❌ Error descargando datos: {e}")
            return {
                "products": [],
                "tenders": [],
                "orders": [],
                "success": False,
                "error": str(e)
            }
    
    async def _download_products(self) -> List[Product]:
        """Descargar productos desde el endpoint"""
        try:
            response = requests.get(f"{self.base_url}/product-sample")
            response.raise_for_status()
            
            data = response.json()
            products = []
            
            for item in data:
                try:
                    # Los productos tienen: row_number, sku, title, description, cost, created_at, updated_at
                    product = Product(
                        id=str(item['sku']),  # Usar SKU como ID
                        name=item['title'],
                        sku=str(item['sku']),
                        sale_price=Decimal(str(item['cost'])),  # Usar cost como sale_price temporalmente
                        cost_price=Decimal(str(item['cost'] * 0.7))  # Estimar costo como 70% del precio
                    )
                    products.append(product)
                except Exception as e:
                    print(f"Error procesando producto {item.get('sku', 'unknown')}: {e}")
                    continue
            
            return products
            
        except Exception as e:
            print(f"Error descargando productos: {e}")
            return []
    
    async def _download_tenders(self) -> List[Tender]:
        """Descargar licitaciones desde el endpoint"""
        try:
            response = requests.get(f"{self.base_url}/tender-sample")
            response.raise_for_status()
            
            data = response.json()
            tenders = []
            
            for item in data:
                try:
                    # Las licitaciones tienen: row_number, id, client, creation_date, delivery_date, delivery_address, contact_phone, contact_email, margin
                    # Usar creation_date como award_date
                    creation_date = datetime.strptime(item['creation_date'], '%Y-%m-%d')
                    
                    tender = Tender(
                        id=str(item['id']),
                        client=item['client'],
                        award_date=creation_date,
                        description=f"Entrega: {item['delivery_date']} - Dirección: {item['delivery_address']}"
                    )
                    tenders.append(tender)
                except Exception as e:
                    print(f"Error procesando licitación {item.get('id', 'unknown')}: {e}")
                    continue
            
            return tenders
            
        except Exception as e:
            print(f"Error descargando licitaciones: {e}")
            return []
    
    async def _download_orders(self, tenders: List[Tender]) -> List[Order]:
        """Descargar órdenes desde el endpoint y filtrar las válidas"""
        try:
            response = requests.get(f"{self.base_url}/order-sample")
            response.raise_for_status()
            
            data = response.json()
            orders = []
            
            # Crear set de tender IDs válidos para búsqueda rápida
            valid_tender_ids = {tender.id for tender in tenders}
            
            print(f"🔍 Licitaciones válidas encontradas: {list(valid_tender_ids)}")
            
            for item in data:
                try:
                    # Las órdenes tienen: row_number, id, tender_id, product_id, quantity, price, observation
                    original_tender_id = str(item['tender_id'])
                    
                    # Normalizar el ID de la licitación
                    normalized_tender_id = self._normalize_tender_id(original_tender_id)
                    
                    # Verificar si la licitación existe (con el ID normalizado)
                    if normalized_tender_id not in valid_tender_ids:
                        print(f"⚠️  Orden {item['id']} ignorada: licitación {original_tender_id} -> {normalized_tender_id} no existe")
                        continue
                    
                    order = Order(
                        id=str(item['id']),
                        tender_id=normalized_tender_id,  # Usar el ID normalizado
                        product_id=str(item['product_id']),
                        quantity=item['quantity']
                    )
                    orders.append(order)
                except Exception as e:
                    print(f"Error procesando orden {item.get('id', 'unknown')}: {e}")
                    continue
            
            return orders
            
        except Exception as e:
            print(f"Error descargando órdenes: {e}")
            return []
    
    async def load_data_to_database(self, data: Dict[str, Any]) -> bool:
        """Cargar los datos descargados a la base de datos"""
        try:
            print("🔄 Cargando datos a la base de datos...")
            
            # Verificar que las tablas existen
            tables_ok = await self.db.create_tables()
            if not tables_ok:
                print("❌ Error verificando tablas")
                return False
            
            # Insertar productos
            if data['products']:
                products_ok = await self.db.insert_products(data['products'])
                if products_ok:
                    print(f"✅ Productos cargados: {len(data['products'])}")
                else:
                    print("❌ Error cargando productos")
            
            # Insertar licitaciones
            if data['tenders']:
                tenders_ok = await self.db.insert_tenders(data['tenders'])
                if tenders_ok:
                    print(f"✅ Licitaciones cargadas: {len(data['tenders'])}")
                else:
                    print("❌ Error cargando licitaciones")
            
            # Insertar órdenes
            if data['orders']:
                orders_ok = await self.db.insert_orders(data['orders'])
                if orders_ok:
                    print(f"✅ Órdenes cargadas: {len(data['orders'])}")
                else:
                    print("❌ Error cargando órdenes")
            
            print("✅ Carga de datos completada")
            return True
            
        except Exception as e:
            print(f"❌ Error cargando datos a la base de datos: {e}")
            return False
    
    async def sync_data(self) -> bool:
        """Sincronizar datos: descargar y cargar a la base de datos"""
        try:
            print("🚀 Iniciando sincronización de datos...")
            
            # Descargar datos
            data = await self.download_data()
            if not data['success']:
                return False
            
            # Cargar a la base de datos
            success = await self.load_data_to_database(data)
            
            if success:
                print("🎉 Sincronización completada exitosamente")
            else:
                print("❌ Error en la sincronización")
            
            return success
            
        except Exception as e:
            print(f"❌ Error en sincronización: {e}")
            return False
