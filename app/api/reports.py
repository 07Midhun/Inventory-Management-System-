from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import List, Optional
from app.db.session import get_db
from app.models.product import Product, StockLevel, StockMovement, Warehouse
from app.api.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/reports", tags=["reports"])


@router.get("/dashboard")
def get_dashboard_stats(
    warehouse_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get dashboard statistics."""
    # Total products
    total_products = db.query(Product).count()
    
    # Total warehouses
    total_warehouses = db.query(Warehouse).count()
    
    # Low stock products count
    low_stock_query = db.query(StockLevel).join(Product).filter(
        StockLevel.quantity <= Product.low_stock_threshold
    )
    if warehouse_id:
        low_stock_query = low_stock_query.filter(StockLevel.warehouse_id == warehouse_id)
    low_stock_count = low_stock_query.count()
    
    # Out of stock products count
    out_of_stock_query = db.query(StockLevel).filter(StockLevel.quantity == 0)
    if warehouse_id:
        out_of_stock_query = out_of_stock_query.filter(StockLevel.warehouse_id == warehouse_id)
    out_of_stock_count = out_of_stock_query.count()
    
    # Total stock value (sum of product price * quantity)
    stock_value_query = db.query(
        func.sum(Product.unit_price * StockLevel.quantity)
    ).join(StockLevel)
    if warehouse_id:
        stock_value_query = stock_value_query.filter(StockLevel.warehouse_id == warehouse_id)
    total_stock_value = stock_value_query.scalar() or 0.0
    
    # Recent movements (last 10)
    movements_query = db.query(StockMovement).order_by(desc(StockMovement.created_at))
    if warehouse_id:
        movements_query = movements_query.filter(StockMovement.warehouse_id == warehouse_id)
    recent_movements = movements_query.limit(10).all()
    
    return {
        "total_products": total_products,
        "total_warehouses": total_warehouses,
        "low_stock_count": low_stock_count,
        "out_of_stock_count": out_of_stock_count,
        "total_stock_value": float(total_stock_value),
        "recent_movements": [
            {
                "id": m.id,
                "product_id": m.product_id,
                "product_name": m.product.name if m.product else None,
                "warehouse_id": m.warehouse_id,
                "warehouse_name": m.warehouse.name if m.warehouse else None,
                "movement_type": m.movement_type,
                "quantity": m.quantity,
                "created_at": m.created_at.isoformat()
            }
            for m in recent_movements
        ]
    }


@router.get("/low-stock")
def get_low_stock_report(
    warehouse_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get report of products with low stock."""
    query = db.query(StockLevel).join(Product).filter(
        StockLevel.quantity <= Product.low_stock_threshold
    )
    
    if warehouse_id:
        query = query.filter(StockLevel.warehouse_id == warehouse_id)
    
    low_stock_items = query.all()
    
    return [
        {
            "product_id": item.product_id,
            "product_name": item.product.name if item.product else None,
            "sku": item.product.sku if item.product else None,
            "warehouse_id": item.warehouse_id,
            "warehouse_name": item.warehouse.name if item.warehouse else None,
            "current_quantity": item.quantity,
            "low_stock_threshold": item.product.low_stock_threshold if item.product else 0,
            "unit_price": float(item.product.unit_price) if item.product else 0.0
        }
        for item in low_stock_items
    ]


@router.get("/stock-value")
def get_stock_value_report(
    warehouse_id: Optional[int] = None,
    category_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get stock value report by product."""
    query = db.query(
        Product.id,
        Product.name,
        Product.sku,
        Product.unit_price,
        StockLevel.warehouse_id,
        Warehouse.name.label("warehouse_name"),
        StockLevel.quantity,
        (Product.unit_price * StockLevel.quantity).label("total_value")
    ).join(StockLevel).join(Warehouse)
    
    if warehouse_id:
        query = query.filter(StockLevel.warehouse_id == warehouse_id)
    
    if category_id:
        query = query.filter(Product.category_id == category_id)
    
    results = query.all()
    
    return [
        {
            "product_id": r.id,
            "product_name": r.name,
            "sku": r.sku,
            "warehouse_id": r.warehouse_id,
            "warehouse_name": r.warehouse_name,
            "quantity": r.quantity,
            "unit_price": float(r.unit_price),
            "total_value": float(r.total_value)
        }
        for r in results
    ]

