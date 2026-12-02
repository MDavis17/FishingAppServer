from typing import Dict

from pydantic import BaseModel


class FeatureFlagsResponse(BaseModel):
    flags: Dict[str, bool]