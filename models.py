from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime
from decimal import Decimal


class Product(BaseModel):
    id: str  # Changed from int to str
    name: str
    sku: str
    sale_price: Decimal = Field(..., description="Precio de venta unitario")
    cost_price: Decimal = Field(..., description="Costo unitario")
    
    @validator('sale_price')
    def validate_sale_price(cls, v):
        if v <= 0:
            raise ValueError('El precio de venta debe ser mayor a 0')
        return v
    
    @validator('cost_price')
    def validate_cost_price(cls, v):
        if v < 0:
            raise ValueError('El costo no puede ser negativo')
        return v
    
    @validator('sale_price', 'cost_price', pre=True)
    def validate_price_relationship(cls, v, values):
        if 'sale_price' in values and 'cost_price' in values:
            if values['sale_price'] <= values['cost_price']:
                raise ValueError('El precio de venta debe ser mayor al costo')
        return v


class Tender(BaseModel):
    id: str  # Changed from int to str
    client: str
    award_date: datetime
    description: Optional[str] = None


class Order(BaseModel):
    id: str  # Changed from int to str
    tender_id: str  # Changed from int to str
    product_id: str  # Changed from int to str
    quantity: int = Field(..., gt=0, description="Cantidad adjudicada")
    
    @validator('quantity')
    def validate_quantity(cls, v):
        if v <= 0:
            raise ValueError('La cantidad debe ser mayor a 0')
        return v


class TenderSummary(BaseModel):
    tender: Tender
    orders: List[Order]
    products: List[Product]
    total_margin: Decimal
    total_revenue: Decimal
    total_cost: Decimal
    order_count: int


class ProductDetail(BaseModel):
    product: Product
    quantity: int
    total_revenue: Decimal
    total_cost: Decimal
    margin: Decimal
    margin_percentage: Decimal
