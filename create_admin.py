
from getpass import getpass
from app.models.booking import Booking

from app.models.user import User
from app.models.booking import Booking
from app.models.flight import Flight

from app.database import SessionLocal
from app.models.user import User
from app.services.security import hash_password


def create_admin():
    db = SessionLocal()

    try:
        name = input("Enter admin name: ")
        email = input("Enter admin email: ")
        password = getpass("Enter admin password: ")

        existing_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_user:
            print("This email is already registered.")
            return

        new_admin = User(
            name=name,
            email=email,
            hashed_password=hash_password(password),
            role="admin"
        )

        db.add(new_admin)
        db.commit()
        db.refresh(new_admin)

        print("Admin created successfully!")
        print("Admin ID:", new_admin.id)
        print("Admin email:", new_admin.email)
        print("Admin role:", new_admin.role)

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
