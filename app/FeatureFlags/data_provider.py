from sqlalchemy.orm import Session

from app.FeatureFlags.models import FeatureFlag


def list_feature_flags(db: Session) -> list[FeatureFlag]:
    return db.query(FeatureFlag).order_by(FeatureFlag.key).all()