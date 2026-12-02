from sqlalchemy import Boolean, Column, Integer, String
from sqlalchemy.dialects.postgresql import ARRAY

from app.Auth.database import Base


class FeatureFlag(Base):
    __tablename__ = "feature_flags"

    id = Column(Integer, primary_key=True, index=True)
    key = Column(String, unique=True, nullable=False, index=True)
    enabled = Column(Boolean, nullable=False, default=False)
    min_app_version = Column(String, nullable=True)
    platforms = Column(ARRAY(String), nullable=False)
    user_ids = Column(ARRAY(Integer), nullable=False, server_default="{}")