from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import app.TrophyCase.service as service
from app.Auth.database import get_db
from app.Auth.dependencies import get_current_user
from app.Auth.models import User
from app.TrophyCase.schemas import TrophyCaseResponse

router = APIRouter()


@router.get("/", response_model=TrophyCaseResponse)
def get_trophy_case(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return service.get_trophy_case(db, current_user.id)