from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

import app.FeatureFlags.service as service
from app.Auth.database import get_db
from app.Auth.dependencies import get_current_user
from app.Auth.models import User
from app.FeatureFlags.schemas import FeatureFlagsResponse

router = APIRouter()


@router.get("/", response_model=FeatureFlagsResponse)
def get_feature_flags(
    platform: str = Query(..., description="Client platform: ios or android"),
    app_version: Optional[str] = Query(None, alias="appVersion"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    normalized = platform.lower()
    if normalized not in service.VALID_PLATFORMS:
        raise HTTPException(
            status_code=400,
            detail="platform must be 'ios' or 'android'",
        )
    flags = service.get_resolved_feature_flags(
        db,
        normalized,
        current_user.id,
        app_version,
    )
    return FeatureFlagsResponse(flags=flags)