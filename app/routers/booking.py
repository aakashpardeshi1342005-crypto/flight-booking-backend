
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.booking import Booking
from app.models.flight import Flight
from app.routers.user import get_current_user
from app.models.user import User
from app.schemas.booking import BookingCreate


router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


# 1. CREATE BOOKING
@router.post("/")
def create_booking(
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        # Find flight and lock its database row
        flight = db.query(Flight).filter(
            Flight.id == booking_data.flight_id
        ).with_for_update().first()

        # Check whether flight exists
        if flight is None:
            raise HTTPException(
                status_code=404,
                detail="Flight not found"
            )

        # Check available seats
        if flight.available_seats < booking_data.seats_booked:
            raise HTTPException(
                status_code=400,
                detail="Not enough seats available"
            )

        # Calculate total price
        total_price = (
            flight.price * booking_data.seats_booked
        )

        # Create new booking
        new_booking = Booking(
            user_id=current_user.id,
            flight_id=flight.id,
            seats_booked=booking_data.seats_booked,
            total_price=total_price
        )

        # Reduce available seats
        flight.available_seats -= booking_data.seats_booked

        # Save booking and seat changes
        db.add(new_booking)
        db.commit()
        db.refresh(new_booking)

        return {
            "message": "Booking successful",
            "booking_id": new_booking.id,
            "flight": flight.flight_name,
            "seats_booked": new_booking.seats_booked,
            "total_price": new_booking.total_price
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception as e:
        db.rollback()
        print("BOOKING ERROR:", repr(e))

        raise HTTPException(
            status_code=500,
            detail="Booking could not be created"
        )


# 2. GET MY BOOKINGS
@router.get("/my-bookings")
def get_my_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    bookings = db.query(Booking).filter(
        Booking.user_id == current_user.id
    ).all()

    return bookings


# 3. GET BOOKING BY ID
@router.get("/{booking_id}")
def get_booking_by_id(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id,
        Booking.user_id == current_user.id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return booking


# 4. CANCEL BOOKING
@router.delete("/{booking_id}")
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id,
        Booking.user_id == current_user.id
    ).with_for_update().first()

    if booking is None:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    if booking.status == "cancelled":
        raise HTTPException(
            status_code=400,
            detail="Booking already cancelled"
        )

    flight = db.query(Flight).filter(
        Flight.id == booking.flight_id
    ).first()

    if flight is None:
        raise HTTPException(
            status_code=404,
            detail="Flight not found"
        )

    try:
        flight.available_seats += booking.seats_booked
        booking.status = "cancelled"

        db.commit()
        db.refresh(booking)

    except Exception as e:
        db.rollback()
        print("CANCELLATION ERROR:", repr(e))

        raise HTTPException(
            status_code=500,
            detail="Booking cancellation failed"
        )

    return {
        "message": "Booking cancelled successfully",
        "booking_id": booking.id,
        "status": booking.status,
        "restored_seats": booking.seats_booked
    }
