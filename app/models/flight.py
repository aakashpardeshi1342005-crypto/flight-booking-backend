from sqlalchemy import Column, Integer, String, Float
from app.database import Base
from sqlalchemy.orm import relationship


class Flight(Base):
    __tablename__ = "flights"

    id = Column(Integer, primary_key=True, index=True)
    flight_name = Column(String(100), nullable=False)
    destination = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    available_seats = Column(Integer, nullable=False, default=100)
    bookings = relationship(
    "Booking",
    back_populates="flight"
)
