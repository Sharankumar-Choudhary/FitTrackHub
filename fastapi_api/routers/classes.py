from fastapi import APIRouter
from sqlalchemy.orm import Session
from fastapi import Depends

from database import get_db
from models import FitnessClass

router = APIRouter(
    tags=["Classes"]
)


@router.get("/classes")
def get_classes(
    branch_id: int,
    db: Session = Depends(get_db)
):

    classes = db.query(
        FitnessClass
    ).filter(
        FitnessClass.branch_id == branch_id
    ).all()

    return classes