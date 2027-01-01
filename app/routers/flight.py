
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.flight import Flight
from app.models.user import User
from app.schemas.flight import FlightCreate, FlightPatch
from app.routers.user import admin_required


router = APIRouter(
    prefix="/flights",
    tags=["Flights"]
)


# 1. CREATE FLIGHT - ADMIN ONLY
@router.post("/")
def create_flight(
    flight: FlightCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_required)
):
    new_flight = Flight(
        flight_name=flight.flight_name,
        destination=flight.destination,
        price=flight.price,
        available_seats=flight.available_seats
    )

    db.add(new_flight)
    db.commit()
    db.refresh(new_flight)

    return {
        "message": "Flight created successfully",
        "flight_id": new_flight.id
    }


# 2. GET ALL FLIGHTS - PUBLIC
@router.get("/")
def get_flights(db: Session = Depends(get_db)):
    flights = db.query(Flight).all()
    return flights


# 3. SEARCH AND FILTER FLIGHTS - PUBLIC
@router.get("/search")
def search_flights(
    destination: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    available_seats: int | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(Flight)

    if destination:
        query = query.filter(
            Flight.destination.ilike(f"%{destination}%")
        )

    if min_price is not None:
        query = query.filter(
            Flight.price >= min_price
        )

    if max_price is not None:
        query = query.filter(
            Flight.price <= max_price
        )

    if available_seats is not None:
        query = query.filter(
            Flight.available_seats >= available_seats
        )

    flights = query.all()

    return {
        "total_flights": len(flights),
        "flights": flights
    }


# 4. GET FLIGHT BY ID - PUBLIC
@router.get("/{flight_id}")
def get_flight(
    flight_id: int,
    db: Session = Depends(get_db)
):
    flight = db.query(Flight).filter(
        Flight.id == flight_id
    ).first()

    if flight is None:
        raise HTTPException(
            status_code=404,
            detail="Flight not found"
        )

    return flight


# 5. DELETE FLIGHT - ADMIN ONLY
@router.delete("/{flight_id}")
def delete_flight(
    flight_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_required)
):
    flight = db.query(Flight).filter(
        Flight.id == flight_id
    ).first()

    if flight is None:
        raise HTTPException(
            status_code=404,
            detail="Flight not found"
        )

    db.delete(flight)
    db.commit()

    return {
        "message": "Flight deleted successfully"
    }


# 6. UPDATE FLIGHT - PUT - ADMIN ONLY
@router.put("/{flight_id}")
def update_flight(
    flight_id: int,
    updated_data: FlightCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_required)
):
    flight = db.query(Flight).filter(
        Flight.id == flight_id
    ).first()

    if flight is None:
        raise HTTPException(
            status_code=404,
            detail="Flight not found"
        )

    flight.flight_name = updated_data.flight_name
    flight.destination = updated_data.destination
    flight.price = updated_data.price
    flight.available_seats = updated_data.available_seats

    db.commit()
    db.refresh(flight)

    return {
        "message": "Flight updated successfully",
        "flight": flight
    }


# 7. PARTIAL UPDATE - PATCH - ADMIN ONLY
@router.patch("/{flight_id}")
def patch_flight(
    flight_id: int,
    updated_data: FlightPatch,
    db: Session = Depends(get_db),
    current_user: User = Depends(admin_required)
):
    flight = db.query(Flight).filter(
        Flight.id == flight_id
    ).first()

    if flight is None:
        raise HTTPException(
            status_code=404,
            detail="Flight not found"
        )

    update_data = updated_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(flight, key, value)

    db.commit()
    db.refresh(flight)

    return {
        "message": "Flight updated successfully",
        "flight": flight
    }
