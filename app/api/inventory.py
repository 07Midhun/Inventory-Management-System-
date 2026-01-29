from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.db.session import get_db
from app.models.product import StockMovement, StockLevel, Product, Warehouse
from app.models.alert import Alert
from app.schemas.product import StockMovementCreate, StockMovementResponse
from app.api.dependencies import get_current_user
from app.models.user import User
from app.core.constants import MOVEMENT_INBOUND, MOVEMENT_OUTBOUND, MOVEMENT_ADJUSTMENT, ALERT_LOW_STOCK, ALERT_OUT_OF_STOCK
from datetime import datetime

router = APIRouter(prefix="/api/inventory", tags=["inventory"])


def update_stock_level(db: Session, product_id: int, warehouse_id: int, quantity_change: int):
    """Update stock level for a product in a warehouse."""
    stock_level = db.query(StockLevel).filter(
        StockLevel.product_id == product_id,
        StockLevel.warehouse_id == warehouse_id
    ).first()
    
    if stock_level:
        stock_level.quantity += quantity_change
        if stock_level.quantity < 0:
            stock_level.quantity = 0
    else:
        # Create new stock level if it doesn't exist
        stock_level = StockLevel(
            product_id=product_id,
            warehouse_id=warehouse_id,
            quantity=quantity_change if quantity_change > 0 else 0
        )
        db.add(stock_level)
    
    db.commit()
    db.refresh(stock_level)
    
    # Check for low stock alerts
    product = db.query(Product).filter(Product.id == product_id).first()
    if product and stock_level.quantity <= product.low_stock_threshold:
        # Check if alert already exists
        existing_alert = db.query(Alert).filter(
            Alert.product_id == product_id,
            Alert.warehouse_id == warehouse_id,
            Alert.is_read == False,
            Alert.alert_type == ALERT_LOW_STOCK
        ).first()
        
        if not existing_alert:
            alert_message = f"Low stock alert: {product.name} has {stock_level.quantity} units remaining (threshold: {product.low_stock_threshold})"
            alert = Alert(
                product_id=product_id,
                warehouse_id=warehouse_id,
                alert_type=ALERT_LOW_STOCK if stock_level.quantity > 0 else ALERT_OUT_OF_STOCK,
                message=alert_message
            )
            db.add(alert)
            db.commit()
    
    return stock_level


@router.post("/movements", response_model=StockMovementResponse, status_code=status.HTTP_201_CREATED)
def create_stock_movement(
    movement: StockMovementCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a stock movement (inbound/outbound/adjustment)."""
    # Verify product exists
    product = db.query(Product).filter(Product.id == movement.product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    # Verify warehouse exists
    warehouse = db.query(Warehouse).filter(Warehouse.id == movement.warehouse_id).first()
    if not warehouse:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Warehouse not found"
        )
    
    # Determine quantity change based on movement type
    quantity_change = 0
    if movement.movement_type == MOVEMENT_INBOUND:
        quantity_change = movement.quantity
    elif movement.movement_type == MOVEMENT_OUTBOUND:
        # Check if enough stock available
        stock_level = db.query(StockLevel).filter(
            StockLevel.product_id == movement.product_id,
            StockLevel.warehouse_id == movement.warehouse_id
        ).first()
        
        if not stock_level or stock_level.quantity < movement.quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient stock. Available: {stock_level.quantity if stock_level else 0}, Requested: {movement.quantity}"
            )
        quantity_change = -movement.quantity
    elif movement.movement_type == MOVEMENT_ADJUSTMENT:
        # Adjustment: set to specific quantity
        stock_level = db.query(StockLevel).filter(
            StockLevel.product_id == movement.product_id,
            StockLevel.warehouse_id == movement.warehouse_id
        ).first()
        current_quantity = stock_level.quantity if stock_level else 0
        quantity_change = movement.quantity - current_quantity
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid movement type: {movement.movement_type}"
        )
    
    # Create movement record
    db_movement = StockMovement(
        product_id=movement.product_id,
        warehouse_id=movement.warehouse_id,
        user_id=current_user.id,
        movement_type=movement.movement_type,
        quantity=movement.quantity,
        reference_number=movement.reference_number,
        notes=movement.notes
    )
    db.add(db_movement)
    
    # Update stock level
    update_stock_level(db, movement.product_id, movement.warehouse_id, quantity_change)
    
    db.commit()
    db.refresh(db_movement)
    return db_movement


@router.get("/movements", response_model=List[StockMovementResponse])
def get_stock_movements(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    product_id: Optional[int] = None,
    warehouse_id: Optional[int] = None,
    movement_type: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get stock movement history with optional filtering."""
    query = db.query(StockMovement)
    
    if product_id:
        query = query.filter(StockMovement.product_id == product_id)
    
    if warehouse_id:
        query = query.filter(StockMovement.warehouse_id == warehouse_id)
    
    if movement_type:
        query = query.filter(StockMovement.movement_type == movement_type)
    
    movements = query.order_by(StockMovement.created_at.desc()).offset(skip).limit(limit).all()
    return movements


@router.get("/movements/{movement_id}", response_model=StockMovementResponse)
def get_stock_movement(
    movement_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a single stock movement by ID."""
    movement = db.query(StockMovement).filter(StockMovement.id == movement_id).first()
    if not movement:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Stock movement not found"
        )
    return movement


@router.get("/alerts", response_model=List[dict])
def get_alerts(
    is_read: Optional[bool] = None,
    alert_type: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all alerts, optionally filtered by read status and type."""
    query = db.query(Alert)
    
    if is_read is not None:
        query = query.filter(Alert.is_read == is_read)
    
    if alert_type:
        query = query.filter(Alert.alert_type == alert_type)
    
    alerts = query.order_by(Alert.created_at.desc()).all()
    
    # Format response
    return [
        {
            "id": alert.id,
            "product_id": alert.product_id,
            "product_name": alert.product.name if alert.product else None,
            "warehouse_id": alert.warehouse_id,
            "warehouse_name": alert.warehouse.name if alert.warehouse else None,
            "alert_type": alert.alert_type,
            "message": alert.message,
            "is_read": alert.is_read,
            "created_at": alert.created_at.isoformat()
        }
        for alert in alerts
    ]


@router.patch("/alerts/{alert_id}/read", status_code=status.HTTP_200_OK)
def mark_alert_read(
    alert_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Mark an alert as read."""
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alert not found"
        )
    
    alert.is_read = True
    db.commit()
    return {"message": "Alert marked as read"}

