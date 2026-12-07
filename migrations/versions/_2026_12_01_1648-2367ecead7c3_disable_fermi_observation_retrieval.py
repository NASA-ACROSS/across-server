"""disable Fermi observation retrieval

Revision ID: 2367ecead7c3
Revises: f07d4081521d
Create Date: 2026-12-01 16:48:44.685118

"""

import uuid
from collections.abc import Sequence

from alembic import op
from sqlalchemy import false, orm, select

import migrations.versions.model_snapshots.models_2026_11_17 as models

# revision identifiers, used by Alembic.
revision: str = "2367ecead7c3"
down_revision: str | None = "f07d4081521d"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

observation_retrieval_setting = models.Setting(
    id=uuid.UUID("829da9f2-ee60-44c3-9dd4-7b0c3129d56d"),
    name="is_observation_retrieval_enabled",
    display_name="Observation Retrieval Enabled",
    description="Enable or disable observation retrieval for this instrument.",
    type="boolean",
)


def upgrade() -> None:
    bind = op.get_bind()
    session = orm.Session(bind=bind)

    # Create setting for observation retrieval
    session.add(observation_retrieval_setting)

    instruments = session.scalars(
        select(models.Instrument)
        .join(models.Telescope)
        .join(models.Observatory)
        .where(models.Observatory.name.contains("Fermi"))
    ).all()

    for instrument in instruments:
        setting = models.InstrumentSetting(
            instrument_id=instrument.id,
            setting_id=observation_retrieval_setting.id,
            value=false(),
        )
        session.add(setting)

    session.commit()


def downgrade() -> None:
    bind = op.get_bind()
    session = orm.Session(bind=bind)

    setting = session.get(models.Setting, observation_retrieval_setting.id)

    # Remove setting for observation retrieval
    session.delete(setting)

    session.commit()
