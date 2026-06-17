from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from database import get_db

from models import (
    Reservation,
    FitnessClass
)

from schemas import ReservationCreate

from auth.oauth2 import (
    get_current_user
)

router = APIRouter(
    tags=["Reservations"]
)

@router.post("/reservations")
def create_reservation(
    request: ReservationCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    fitness_class = db.query(
        FitnessClass
    ).filter(
        FitnessClass.id == request.class_id
    ).first()

    if not fitness_class:
        raise HTTPException(
            status_code=404,
            detail="Class not found"
        )

    active_count = db.query(
        Reservation
    ).filter(
        Reservation.fitness_class_id == request.class_id,
        Reservation.status == "ACTIVE"
    ).count()

    if active_count >= fitness_class.max_capacity:
        raise HTTPException(
            status_code=400,
            detail="Class Full"
        )

    reservation = Reservation(
        user_id=current_user.id,
        fitness_class_id=request.class_id
    )

    db.add(reservation)
    db.commit()

    return {
        "message": "Reservation Successful"
    }

@router.get("/user/reservations")
def my_reservations(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return db.query(
        Reservation
    ).filter(
        Reservation.user_id == current_user.id
    ).all()

@router.patch(
    "/reservations/{reservation_id}/cancel"
)
def cancel_reservation(
    reservation_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    reservation = db.query(
        Reservation
    ).filter(
        Reservation.id == reservation_id,
        Reservation.user_id == current_user.id
    ).first()

    if not reservation:

        raise HTTPException(
            status_code=404,
            detail="Reservation Not Found"
        )

    reservation.status = "CANCELLED"

    db.commit()

    return {
        "message":
        "Reservation Cancelled"
    }