from typing import Optional

from sqlalchemy.orm import Session

import app.FeatureFlags.data_provider as data_provider
from app.FeatureFlags.models import FeatureFlag

VALID_PLATFORMS = frozenset({"ios", "android"})


def _resolve_flag(
    row: FeatureFlag,
    platform: str,
    user_id: int,
    app_version: Optional[str],
) -> bool:
    # When app_version is wired, compare against row.min_app_version here
    # if row.min_app_version and app_version:
    #     if version_less_than(app_version, row.min_app_version):
    #         return False

    if platform not in (row.platforms or []):
        return False
    if not row.enabled:
        return False
    if row.user_ids and user_id not in row.user_ids:
        return False
    return True


def get_resolved_feature_flags(
    db: Session,
    platform: str,
    user_id: int,
    app_version: Optional[str] = None,
) -> dict[str, bool]:
    rows = data_provider.list_feature_flags(db)
    return {
        row.key: _resolve_flag(row, platform, user_id, app_version)
        for row in rows
    }