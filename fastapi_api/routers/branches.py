from fastapi import APIRouter
from sqlalchemy.orm import Session
from fastapi import Depends

from database import get_db
from models import StudioBranch

router = APIRouter(
    tags=["Branches"]
)


@router.get("/branches")
def get_branches(
    db: Session = Depends(get_db)
):
    return db.query(
        StudioBranch
    ).all()