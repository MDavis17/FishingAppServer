"""add feature_flags table

Revision ID: k1l2m3n4o5p6
Revises: j0k1l2m3n4o5
Create Date: 2026-12-02 12:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "k1l2m3n4o5p6"
down_revision: Union[str, Sequence[str], None] = "j0k1l2m3n4o5"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

SEED_KEYS = (
    "mobile_onboarding_v1",
    "mobile_research_ocean_v1",
    "mobile_research_bait_v1",
    "mobile_research_techniques_v1",
)


def upgrade() -> None:
    op.create_table(
        "feature_flags",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("key", sa.String(), nullable=False),
        sa.Column("enabled", sa.Boolean(), nullable=False),
        sa.Column("min_app_version", sa.String(), nullable=True),
        sa.Column("platforms", postgresql.ARRAY(sa.String()), nullable=False),
        sa.Column(
            "user_ids",
            postgresql.ARRAY(sa.Integer()),
            nullable=False,
            server_default=sa.text("'{}'::integer[]"),
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        op.f("ix_feature_flags_id"),
        "feature_flags",
        ["id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_feature_flags_key"),
        "feature_flags",
        ["key"],
        unique=True,
    )
    op.alter_column("feature_flags", "user_ids", server_default=None)

    for key in SEED_KEYS:
        op.execute(
            sa.text(
                """
                INSERT INTO feature_flags (key, enabled, min_app_version, platforms, user_ids)
                VALUES (
                    :key,
                    false,
                    NULL,
                    ARRAY['ios', 'android']::varchar[],
                    ARRAY[]::integer[]
                )
                """
            ).bindparams(key=key)
        )


def downgrade() -> None:
    op.drop_index(op.f("ix_feature_flags_key"), table_name="feature_flags")
    op.drop_index(op.f("ix_feature_flags_id"), table_name="feature_flags")
    op.drop_table("feature_flags")