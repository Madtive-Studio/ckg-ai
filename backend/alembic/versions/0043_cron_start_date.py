"""cron_configs.start_date — floor for the scheduled lookback window

A scheduled fire never processes a date before start_date, so a fresh schedule ramps
1 → 2 → N days instead of reaching back past the day it was started. NULL = no floor.

Revision ID: 0043_cron_start_date
Revises: 0042_scraper_verification
Create Date: 2026-12-02

"""
from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0043_cron_start_date"
down_revision: str | None = "0042_scraper_verification"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("cron_configs", sa.Column("start_date", sa.Date(), nullable=True))


def downgrade() -> None:
    op.drop_column("cron_configs", "start_date")
