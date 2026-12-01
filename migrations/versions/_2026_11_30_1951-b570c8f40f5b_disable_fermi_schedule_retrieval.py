"""disable Fermi schedule retrieval

Revision ID: b570c8f40f5b
Revises: 49e257836a98
Create Date: 2026-11-30 19:51:27.224743

"""

import uuid
from collections.abc import Sequence

from alembic import op
from sqlalchemy import false, orm, select

import migrations.versions.model_snapshots.models_2026_11_31 as models

# revision identifiers, used by Alembic.
revision: str = "b570c8f40f5b"
down_revision: str | None = "49e257836a98"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


schedule_retrieval_setting = models.Setting(
    id=uuid.UUID("fdfe93cc-6398-4d7f-8253-af553ef66148"),
    name="is_schedule_retrieval_enabled",
    display_name="Schedule Retrieval Enabled",
    description="Enable or disable schedule retrieval for this telescope.",
    type="boolean",
)


def upgrade() -> None:
    bind = op.get_bind()
    session = orm.Session(bind=bind)

    # Create Setting for Fermi schedule retrieval
    session.add(schedule_retrieval_setting)

    telescopes = session.scalars(
        select(models.Telescope)
        .join(models.Observatory)
        .where(models.Observatory.name.contains("Fermi"))
    ).all()

    for telescope in telescopes:
        setting = models.TelescopeSetting(
            telescope_id=telescope.id,
            setting_id=schedule_retrieval_setting.id,
            value=false(),
        )
        session.add(setting)

    session.commit()


def downgrade() -> None:
    bind = op.get_bind()
    session = orm.Session(bind=bind)

    setting = session.get(models.Setting, schedule_retrieval_setting.id)

    # Remove Setting for Fermi schedule retrieval
    session.delete(setting)

    session.commit()
