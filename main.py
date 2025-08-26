from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
from typing import List, Optional
from decimal import Decimal

from models import Product, Tender, Order, TenderSummary, ProductDetail
from database import DatabaseManager
from data_loader import DataLoader

app = FastAPI(
    title="Sistema de Gestión de Licitaciones",
    description="Sistema para gestionar licitaciones, productos y márgenes",
    version="1.0.0"
)

# Configurar templates
templates = Jinja2Templates(directory="templates")

# Inicializar managers
db = DatabaseManager()
data_loader = DataLoader()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Página principal del sistema"""
    try:
        # Obtener estadísticas básicas
        tenders = await db.get_all_tenders()
        products = await db.get_all_products()
        
        # Filtrar licitaciones que tienen productos y calcular totales
        tenders_with_products = []
        total_margin = Decimal('0')
        total_revenue = Decimal('0')
        total_cost = Decimal('0')
        
        for tender in tenders:
            summary = await db.get_tender_summary(tender.id)
            if summary and summary.order_count > 0:  # Solo licitaciones con productos
                tenders_with_products.append(tender)
                total_margin += summary.total_margin
                total_revenue += summary.total_revenue
                total_cost += summary.total_cost
        
        stats = {
            "total_tenders": len(tenders_with_products),  # Solo licitaciones con productos
            "total_products": len(products),
            "total_margin": total_margin,
            "total_revenue": total_revenue,
            "total_cost": total_cost
        }
        
        return templates.TemplateResponse("index.html", {
            "request": request,
            "stats": stats,
            "tenders": tenders_with_products[:5]  # Mostrar solo las últimas 5 con productos
        })
    except Exception as e:
        return templates.TemplateResponse("error.html", {
            "request": request,
            "error": str(e)
        })

@app.get("/sync", response_class=HTMLResponse)
async def sync_data_page(request: Request):
    """Página para sincronizar datos"""
    return templates.TemplateResponse("sync.html", {"request": request})

@app.post("/api/sync")
async def sync_data():
    """Endpoint para sincronizar datos desde los endpoints externos"""
    try:
        success = await data_loader.sync_data()
        if success:
            return {"success": True, "message": "Datos sincronizados exitosamente"}
        else:
            raise HTTPException(status_code=500, detail="Error en la sincronización")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/tenders", response_class=HTMLResponse)
async def list_tenders(request: Request):
    """Lista todas las licitaciones"""
    try:
        tenders = await db.get_all_tenders()
        
        # Obtener resumen de cada licitación
        tender_summaries = []
        for tender in tenders:
            summary = await db.get_tender_summary(tender.id)
            if summary:
                tender_summaries.append(summary)
        
        return templates.TemplateResponse("tenders.html", {
            "request": request,
            "tenders": tender_summaries
        })
    except Exception as e:
        return templates.TemplateResponse("error.html", {
            "request": request,
            "error": str(e)
        })

@app.get("/tenders/{tender_id}", response_class=HTMLResponse)
async def tender_detail(request: Request, tender_id: str):
    """Detalle de una licitación específica"""
    try:
        summary = await db.get_tender_summary(tender_id)
        if not summary:
            raise HTTPException(status_code=404, detail="Licitación no encontrada")
        
        product_details = await db.get_product_details_by_tender(tender_id)
        
        return templates.TemplateResponse("tender_detail.html", {
            "request": request,
            "summary": summary,
            "product_details": product_details
        })
    except HTTPException:
        raise
    except Exception as e:
        return templates.TemplateResponse("error.html", {
            "request": request,
            "error": str(e)
        })

@app.get("/products", response_class=HTMLResponse)
async def list_products(request: Request):
    """Lista todos los productos"""
    try:
        products = await db.get_all_products()
        return templates.TemplateResponse("products.html", {
            "request": request,
            "products": products
        })
    except Exception as e:
        return templates.TemplateResponse("error.html", {
            "request": request,
            "error": str(e)
        })

# API endpoints para uso programático
@app.get("/api/tenders")
async def api_get_tenders():
    """API: Obtener todas las licitaciones"""
    try:
        tenders = await db.get_all_tenders()
        return {"tenders": [tender.dict() for tender in tenders]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/tenders/{tender_id}")
async def api_get_tender(tender_id: str):
    """API: Obtener una licitación específica"""
    try:
        summary = await db.get_tender_summary(tender_id)
        if not summary:
            raise HTTPException(status_code=404, detail="Licitación no encontrada")
        return summary.dict()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/products")
async def api_get_products():
    """API: Obtener todos los productos"""
    try:
        products = await db.get_all_products()
        return {"products": [product.dict() for product in products]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/tenders/{tender_id}/products")
async def api_get_tender_products(tender_id: str):
    """API: Obtener productos de una licitación específica"""
    try:
        product_details = await db.get_product_details_by_tender(tender_id)
        return {"product_details": [detail.dict() for detail in product_details]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
