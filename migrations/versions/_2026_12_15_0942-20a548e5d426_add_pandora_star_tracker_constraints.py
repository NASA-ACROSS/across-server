"""add Pandora star tracker constraints

Revision ID: 20a548e5d426
Revises: 2367ecead7c3
Create Date: 2026-12-15 09:42:53.592581

"""

import uuid
from collections.abc import Sequence

from across.tools.core.enums import ConstraintType
from across.tools.core.enums.roll_angle_component_constraint_mode import (
    ComponentConstraintMode,
)
from across.tools.core.schemas import (
    RollAngleAllowedRange,
    RollAngleConstrainingObject,
    SpacecraftComponentVector,
)
from across.tools.visibility.constraints import (
    MoonAngleConstraint,
    RollAngleConstraint,
    SunAngleConstraint,
)
from alembic import op
from sqlalchemy import orm, update

import migrations.versions.model_snapshots.models_2026_11_16 as models

# revision identifiers, used by Alembic.
revision: str = "20a548e5d426"
down_revision: str | None = "2367ecead7c3"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

PANDORA_OBSERVATORY_UUID = "d5417cb0-5f4f-4e79-9a81-49eb77cfaea7"


def upgrade() -> None:
    """
    Add Pandora star tracker constraints and update its constraint values to the
    most recent values published by the Pandora's internal visibility calculator.
    https://github.com/PandoraMission/pandora-visibility/
    """
    bind = op.get_bind()
    session = orm.Session(bind=bind, expire_on_commit=False)

    # Create the Pandora star tracker constraint
    star_tracker_1 = SpacecraftComponentVector(
        name="Pandora Star Tracker 1",
        x=0.6804,
        y=-0.7071,
        z=-0.1923,
        constraining_bodies=[
            RollAngleConstrainingObject(
                name="sun",
                min_angle=50,
            ),
            RollAngleConstrainingObject(
                name="moon",
                min_angle=20,
            ),
            RollAngleConstrainingObject(
                name="earth",
                min_angle=30,
            ),
        ],
    )

    star_tracker_2 = SpacecraftComponentVector(
        name="Pandora Star Tracker 2",
        x=0.6804,
        y=0.7071,
        z=-0.1923,
        constraining_bodies=[
            RollAngleConstrainingObject(
                name="sun",
                min_angle=50,
            ),
            RollAngleConstrainingObject(
                name="moon",
                min_angle=20,
            ),
            RollAngleConstrainingObject(
                name="earth",
                min_angle=30,
            ),
        ],
    )

    pandora_roll_angle_constraint = models.Constraint(
        id=uuid.UUID("27944428-f2f6-4c70-ab1b-63452537c932"),
        constraint_type=ConstraintType.ROLL,
        constraint_parameters=RollAngleConstraint(
            constrained_components=[star_tracker_1, star_tracker_2],
            component_constraint_mode=ComponentConstraintMode.ALL,
            allowed_roll=RollAngleAllowedRange(
                step_size=5,
            ),
        ).model_dump(),
    )
    session.add(pandora_roll_angle_constraint)

    # Add this constraint to the Pandora instruments
    pandora_observatory = (
        session.query(models.Observatory)
        .where(models.Observatory.id == PANDORA_OBSERVATORY_UUID)
        .first()
    )
    if pandora_observatory is not None:
        for telescope in pandora_observatory.telescopes:
            for instrument in telescope.instruments:
                instrument.constraints.extend([pandora_roll_angle_constraint])
                session.add(instrument)

    # Update Sun and Moon angle constraints to the values from Pandora's internal visibility calculator
    sun_angle_constraint = SunAngleConstraint(
        min_angle=91.0,
    )
    sun_angle_constraint_update = (
        update(models.Constraint)
        .where(models.Constraint.id == "86398a06-4d2c-4765-aece-be1697cefd82")
        .values(constraint_parameters=sun_angle_constraint.model_dump())
    )
    session.execute(sun_angle_constraint_update)

    moon_angle_constraint = MoonAngleConstraint(
        min_angle=20.0,
    )
    moon_angle_constraint_update = (
        update(models.Constraint)
        .where(models.Constraint.id == "0d417d1c-50b8-4c35-8d12-ab4b3a93c851")
        .values(constraint_parameters=moon_angle_constraint.model_dump())
    )
    session.execute(moon_angle_constraint_update)

    session.commit()


def downgrade() -> None:
    """
    Remove the star tracker constraints but keep the fixes for the
    incorrect Sun and Moon angle constraint values.
    """
    bind = op.get_bind()
    session = orm.Session(bind=bind, expire_on_commit=False)

    pandora_star_tracker_constraint = (
        session.query(models.Constraint)
        .where(models.Constraint.id == "27944428-f2f6-4c70-ab1b-63452537c932")
        .first()
    )

    session.delete(pandora_star_tracker_constraint)
    session.commit()
