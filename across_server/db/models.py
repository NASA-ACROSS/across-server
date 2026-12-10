import uuid
from datetime import datetime, timezone

from geoalchemy2 import Geography, WKBElement
from sqlalchemy import (
    JSON,
    REAL,
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    MetaData,
    String,
    Table,
    UniqueConstraint,
    desc,
)
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
)

from ..core.enums.visibility_type import VisibilityType
from .config import config

base_metadata = MetaData(schema=config.ACROSS_DB_NAME, quote_schema=True)


class Base(AsyncAttrs, DeclarativeBase):
    metadata = base_metadata
    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )


## Mixins ##
class CreatableMixin:
    created_by_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), nullable=True, index=True
    )
    created_on: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        index=True,
        default=lambda: datetime.now(timezone.utc).replace(tzinfo=None),
    )


class ModifiableMixin:
    modified_by_id: Mapped[uuid.UUID | None] = mapped_column(
        PG_UUID(as_uuid=True), nullable=True
    )
    modified_on: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        index=True,
        onupdate=lambda: datetime.now(timezone.utc).replace(tzinfo=None),
    )


## Associations/Join Tables ##
user_group = Table(
    "user_group",
    Base.metadata,
    Column("user_id", ForeignKey("user.id"), primary_key=True),
    Column("group_id", ForeignKey("group.id"), primary_key=True),
)

user_role = Table(
    "user_role",
    Base.metadata,
    Column("user_id", ForeignKey("user.id"), primary_key=True),
    Column("role_id", ForeignKey("role.id"), primary_key=True),
)

user_group_role = Table(
    "user_group_role",
    Base.metadata,
    Column("user_id", ForeignKey("user.id"), primary_key=True),
    Column("group_role_id", ForeignKey("group_role.id"), primary_key=True),
)

user_service_account = Table(
    "user_service_account",
    Base.metadata,
    Column("user_id", ForeignKey("user.id"), primary_key=True),
    Column("service_account_id", ForeignKey("service_account.id"), primary_key=True),
    # service_account_id can only appear once since SA can only be linked once PER user.
    UniqueConstraint("service_account_id", name="uq_service_account_id"),
)

service_account_role = Table(
    "service_account_role",
    Base.metadata,
    Column("service_account_id", ForeignKey("service_account.id"), primary_key=True),
    Column("role_id", ForeignKey("role.id"), primary_key=True),
)

service_account_group_role = Table(
    "service_account_group_role",
    Base.metadata,
    Column("service_account_id", ForeignKey("service_account.id"), primary_key=True),
    Column("group_role_id", ForeignKey("group_role.id"), primary_key=True),
)

role_permission = Table(
    "role_permission",
    Base.metadata,
    Column("permission_id", ForeignKey("permission.id"), primary_key=True),
    Column("role_id", ForeignKey("role.id"), primary_key=True),
)

group_role_permission = Table(
    "group_role_permission",
    Base.metadata,
    Column("permission_id", ForeignKey("permission.id"), primary_key=True),
    Column("group_role_id", ForeignKey("group_role.id"), primary_key=True),
)

group_observatory = Table(
    "group_observatory",
    Base.metadata,
    Column("group_id", ForeignKey("group.id"), primary_key=True),
    Column("observatory_id", ForeignKey("observatory.id"), primary_key=True),
)


instrument_constraint = Table(
    "instrument_constraint",
    Base.metadata,
    Column("instrument_id", ForeignKey("instrument.id"), primary_key=True),
    Column("constraint_id", ForeignKey("constraint.id"), primary_key=True),
)

localization_localization_contour = Table(
    "localization_localization_contour",
    Base.metadata,
    Column("localization_id", ForeignKey("localization.id"), primary_key=True),
    Column(
        "localization_contour_id",
        ForeignKey("localization_contour.id"),
        primary_key=True,
    ),
)


class EarthLocationParameters(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "earth_location_parameters"

    observatory_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True
    )
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    height: Mapped[float] = mapped_column(Float, nullable=False)


class TLEParameters(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "tle_parameters"

    observatory_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True
    )
    norad_id: Mapped[int] = mapped_column(Integer, nullable=False)
    norad_satellite_name: Mapped[str] = mapped_column(String(69), nullable=False)
    __table_args__ = (
        UniqueConstraint(
            "norad_id", "observatory_id", name="uq_norad_id_observatory_id"
        ),  # Enforce uniqueness
    )


class JPLEphemerisParameters(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "jpl_ephemeris_parameters"

    observatory_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True
    )
    naif_id: Mapped[int] = mapped_column(Integer, nullable=False)
    __table_args__ = (
        UniqueConstraint(
            "naif_id", "observatory_id", name="uq_naif_id_observatory_id"
        ),  # Enforce uniqueness
    )


class SpiceKernelParameters(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "spice_kernel_parameters"

    observatory_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True
    )
    naif_id: Mapped[int] = mapped_column(Integer, nullable=False)
    spice_kernel_url: Mapped[str] = mapped_column(String(256), nullable=False)


class ObservatoryEphemerisType(Base):
    __tablename__ = "observatory_ephemeris_type"
    __allow_unmapped__ = True

    observatory_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("observatory.id"), primary_key=True
    )
    ephemeris_type: Mapped[str] = mapped_column(
        String(10), nullable=False, primary_key=True
    )
    priority: Mapped[int] = mapped_column(Integer, nullable=False)

    parameters: Base | None = None

    # Relationship to Observatory
    observatory: Mapped["Observatory"] = relationship(
        "Observatory", back_populates="ephemeris_types"
    )

    __table_args__ = (
        UniqueConstraint(
            "observatory_id",
            "ephemeris_type",
            "priority",
            name="uq_observatory_type_priority",
        ),
    )


# Application Models
class GroupInvite(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "group_invite"

    group_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("group.id"),
    )
    receiver_email: Mapped[str] = mapped_column(String(100))
    receiver_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("user.id"),
        nullable=True,
    )
    sender_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("user.id"),
    )

    receiver: Mapped["User"] = relationship(
        back_populates="received_invites",
        foreign_keys=[receiver_id],
        lazy="selectin",
    )

    sender: Mapped["User"] = relationship(
        back_populates="sent_invites",
        foreign_keys=[sender_id],
        lazy="selectin",
    )

    group: Mapped["Group"] = relationship(
        back_populates="invites",
        foreign_keys=[group_id],
        lazy="selectin",
    )


class Permission(Base, CreatableMixin):
    __tablename__ = "permission"

    name: Mapped[str] = mapped_column(String(100), unique=True, index=True)

    roles: Mapped[list["Role"]] = relationship(
        secondary=role_permission, back_populates="permissions", lazy="selectin"
    )

    group_roles: Mapped[list["GroupRole"]] = relationship(
        secondary=group_role_permission, back_populates="permissions", lazy="selectin"
    )


class Role(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "role"

    name: Mapped[str] = mapped_column(String(100))

    users: Mapped[list["User"]] = relationship(
        secondary=user_role, back_populates="roles", lazy="selectin"
    )
    permissions: Mapped[list["Permission"]] = relationship(
        secondary=role_permission, back_populates="roles", lazy="selectin"
    )
    service_accounts: Mapped[list["ServiceAccount"] | None] = relationship(
        secondary=service_account_role,
        back_populates="roles",
        lazy="selectin",
    )


class GroupRole(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "group_role"

    name: Mapped[str] = mapped_column(String(100))
    group_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("group.id")
    )

    group: Mapped["Group"] = relationship(
        foreign_keys=[group_id], back_populates="roles"
    )
    users: Mapped[list["User"] | None] = relationship(
        secondary=user_group_role, back_populates="group_roles", lazy="selectin"
    )
    service_accounts: Mapped[list["ServiceAccount"] | None] = relationship(
        secondary=service_account_group_role,
        back_populates="group_roles",
        lazy="selectin",
    )
    permissions: Mapped[list["Permission"]] = relationship(
        secondary=group_role_permission, back_populates="group_roles", lazy="selectin"
    )


class ServiceAccount(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "service_account"

    expiration: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    expiration_duration: Mapped[int] = mapped_column(Integer, nullable=False)
    hashed_key: Mapped[str] = mapped_column(String, nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str] = mapped_column(String, nullable=True)

    user: Mapped[list["User"]] = relationship(
        secondary=user_service_account,
        back_populates="service_accounts",
        lazy="selectin",
    )
    roles: Mapped[list["Role"] | None] = relationship(
        secondary=service_account_role,
        back_populates="service_accounts",
        lazy="selectin",
    )
    group_roles: Mapped[list["GroupRole"]] = relationship(
        secondary=service_account_group_role,
        back_populates="service_accounts",
        lazy="selectin",
    )


class User(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "user"

    username: Mapped[str] = mapped_column(String(25), index=True)
    first_name: Mapped[str] = mapped_column(String(50))
    last_name: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    is_deleted: Mapped[bool] = mapped_column(Boolean, default=False, index=True)

    @property
    def full_name(self) -> str:
        return self.first_name + " " + self.last_name

    groups: Mapped[list["Group"]] = relationship(
        secondary=user_group, back_populates="users", lazy="selectin"
    )
    roles: Mapped[list["Role"]] = relationship(
        secondary=user_role, back_populates="users", lazy="selectin"
    )
    group_roles: Mapped[list["GroupRole"]] = relationship(
        secondary=user_group_role, back_populates="users", lazy="selectin"
    )
    received_invites: Mapped[list["GroupInvite"]] = relationship(
        back_populates="receiver",
        lazy="selectin",
        foreign_keys=[GroupInvite.receiver_id],
    )
    sent_invites: Mapped[list["GroupInvite"]] = relationship(
        back_populates="sender",
        lazy="selectin",
        foreign_keys=[GroupInvite.sender_id],
    )
    service_accounts: Mapped[list["ServiceAccount"]] = relationship(
        secondary=user_service_account,
        back_populates="user",
        lazy="selectin",
    )


class Group(Base, CreatableMixin, ModifiableMixin):
    __tablename__: str = "group"

    name: Mapped[str] = mapped_column(String(256))
    short_name: Mapped[str] = mapped_column(String(25), index=True)

    users: Mapped[list["User"]] = relationship(
        secondary=user_group, back_populates="groups", lazy="selectin"
    )
    observatories: Mapped[list["Observatory"]] = relationship(
        secondary=group_observatory, back_populates="group", lazy="selectin"
    )
    roles: Mapped[list["GroupRole"]] = relationship(
        back_populates="group",
        lazy="selectin",
        cascade="all,delete",
    )
    invites: Mapped[list["GroupInvite"]] = relationship(
        back_populates="group", lazy="selectin"
    )


class Observatory(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "observatory"

    name: Mapped[str] = mapped_column(String(100))
    short_name: Mapped[str] = mapped_column(String(50), nullable=True)
    type: Mapped[str] = mapped_column(String(25), nullable=False)
    reference_url: Mapped[str] = mapped_column(String, nullable=True)
    is_operational: Mapped[bool] = mapped_column(Boolean, default=True)

    telescopes: Mapped[list["Telescope"]] = relationship(
        back_populates="observatory", lazy="selectin", cascade="all,delete"
    )
    group: Mapped["Group"] = relationship(
        secondary=group_observatory,
        back_populates="observatories",
        lazy="noload",
    )
    ephemeris_types: Mapped[list["ObservatoryEphemerisType"]] = relationship(
        "ObservatoryEphemerisType", back_populates="observatory", cascade="all,delete"
    )
    operational_begin_date: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )
    operational_end_date: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )


class Telescope(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "telescope"

    name: Mapped[str] = mapped_column(String(100))
    short_name: Mapped[str] = mapped_column(String(50), nullable=True)
    observatory_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey(Observatory.id)
    )
    reference_url: Mapped[str] = mapped_column(String, nullable=True)
    is_operational: Mapped[bool] = mapped_column(Boolean, default=True)
    is_observation_request_enabled: Mapped[bool] = mapped_column(Boolean, default=False)

    observatory: Mapped["Observatory"] = relationship(
        back_populates="telescopes", lazy="selectin"
    )
    instruments: Mapped[list["Instrument"]] = relationship(
        back_populates="telescope", lazy="selectin", cascade="all,delete"
    )
    schedules: Mapped[list["Schedule"]] = relationship(
        back_populates="telescope", lazy="noload"
    )
    schedule_cadences: Mapped[list["ScheduleCadence"]] = relationship(
        back_populates="telescope", lazy="selectin", cascade="all,delete"
    )
    settings: Mapped[list["TelescopeSetting"]] = relationship(
        back_populates="telescope", lazy="selectin", cascade="all,delete"
    )


class Instrument(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "instrument"

    name: Mapped[str] = mapped_column(String(100))
    short_name: Mapped[str] = mapped_column(String(50), nullable=True)
    telescope_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey(Telescope.id)
    )
    type: Mapped[str] = mapped_column(String(50))
    field_of_view: Mapped[str] = mapped_column(String(50))
    reference_url: Mapped[str] = mapped_column(String, nullable=True)
    is_operational: Mapped[bool] = mapped_column(Boolean, default=True)
    is_observation_request_enabled: Mapped[bool] = mapped_column(Boolean, default=False)
    observation_strategy: Mapped[str] = mapped_column(String(50))

    telescope: Mapped["Telescope"] = relationship(
        back_populates="instruments", lazy="selectin"
    )
    footprints: Mapped[list["Footprint"]] = relationship(
        back_populates="instrument", lazy="noload", cascade="all,delete"
    )

    observations: Mapped[list["Observation"]] = relationship(
        back_populates="instrument", lazy="noload"
    )
    filters: Mapped[list["Filter"]] = relationship(
        back_populates="instrument", lazy="noload", cascade="all,delete"
    )
    settings: Mapped[list["InstrumentSetting"]] = relationship(
        back_populates="instrument", lazy="selectin", cascade="all,delete"
    )
    visibility_type: Mapped[VisibilityType] = mapped_column(String(10), nullable=True)
    observation_requests: Mapped[list["ObservationRequest"]] = relationship(
        back_populates="instrument", lazy="noload", cascade="all,delete"
    )
    constraints: Mapped[list["Constraint"]] = relationship(
        secondary=instrument_constraint,
        back_populates="instruments",
        lazy="selectin",
        cascade="all,delete",
    )


class Filter(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "filter"

    name: Mapped[str] = mapped_column(String(50))
    peak_wavelength: Mapped[float] = mapped_column(Float, nullable=True)
    min_wavelength: Mapped[float] = mapped_column(Float)
    max_wavelength: Mapped[float] = mapped_column(Float)
    is_operational: Mapped[bool] = mapped_column(Boolean, default=True)
    sensitivity_depth_unit: Mapped[str] = mapped_column(String(50), nullable=True)
    sensitivity_depth: Mapped[float] = mapped_column(Float, nullable=True)
    sensitivity_time_seconds: Mapped[float] = mapped_column(Float, nullable=True)
    reference_url: Mapped[str] = mapped_column(String, nullable=True)
    instrument_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey(Instrument.id)
    )

    instrument: Mapped["Instrument"] = relationship(
        back_populates="filters", lazy="selectin"
    )


class Footprint(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "footprint"

    instrument_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey(Instrument.id)
    )
    polygon: Mapped[WKBElement] = mapped_column(
        Geography("POLYGON", srid=4326), nullable=True
    )

    instrument: Mapped["Instrument"] = relationship(
        back_populates="footprints", lazy="selectin"
    )


class Schedule(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "schedule"

    telescope_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey(Telescope.id)
    )
    date_range_begin: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    date_range_end: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    status: Mapped[str] = mapped_column(String(50), nullable=False)
    external_id: Mapped[str] = mapped_column(String(256), nullable=True)
    name: Mapped[str] = mapped_column(String(256), nullable=False)
    fidelity: Mapped[str] = mapped_column(String(50), default="high", nullable=False)
    checksum: Mapped[str] = mapped_column(String(128), nullable=False)
    observation_count: Mapped[int] = mapped_column(Integer, nullable=False)
    telescope: Mapped["Telescope"] = relationship(
        back_populates="schedules", lazy="noload"
    )

    observations: Mapped[list["Observation"]] = relationship(
        back_populates="schedule", lazy="selectin", cascade="all,delete"
    )

    __table_args__ = (
        Index("ix_schedule_date_range", "date_range_begin", "date_range_end"),
        Index("ix_schedule_date_range_begin", "date_range_begin"),
        Index("ix_schedule_date_range_end", "date_range_end"),
        Index("ix_schedule_checksum", "checksum", unique=True),
    )


class ScheduleCadence(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "schedule_cadence"

    telescope_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey(Telescope.id)
    )
    schedule_status: Mapped[str] = mapped_column(String(50), nullable=False)
    cron: Mapped[str] = mapped_column(String(50), nullable=True)
    telescope: Mapped["Telescope"] = relationship(
        back_populates="schedule_cadences", lazy="selectin"
    )


class Observation(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "observation"

    instrument_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey(Instrument.id)
    )
    schedule_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey(Schedule.id),
        index=True,
    )
    object_name: Mapped[str] = mapped_column(String(100))
    pointing_ra: Mapped[float | None] = mapped_column(REAL())
    pointing_dec: Mapped[float | None] = mapped_column(REAL())
    pointing_position: Mapped[WKBElement | None] = mapped_column(
        Geography("POINT", srid=4326), nullable=True
    )
    date_range_begin: Mapped[datetime] = mapped_column(DateTime)
    date_range_end: Mapped[datetime] = mapped_column(DateTime)
    external_observation_id: Mapped[str] = mapped_column(String(50))
    type: Mapped[str] = mapped_column(String(50))  # Enum
    status: Mapped[str] = mapped_column(String(50))  # Enum
    exposure_time: Mapped[float | None] = mapped_column(REAL())
    reason: Mapped[str | None] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(String(100))
    proposal_reference: Mapped[str | None] = mapped_column(String(100))
    object_ra: Mapped[float | None] = mapped_column(REAL())
    object_dec: Mapped[float | None] = mapped_column(REAL())
    object_position: Mapped[WKBElement | None] = mapped_column(
        Geography("POINT", srid=4326), nullable=True
    )
    pointing_angle: Mapped[float | None] = mapped_column(Float)
    depth_value: Mapped[float | None] = mapped_column(REAL())
    depth_unit: Mapped[str | None] = mapped_column(String(50))  # Enum
    max_wavelength: Mapped[float | None] = mapped_column(Float)
    min_wavelength: Mapped[float | None] = mapped_column(Float)
    peak_wavelength: Mapped[float | None] = mapped_column(Float)
    filter_name: Mapped[str | None] = mapped_column(String(50))

    # explicit ivoa ObsLocTap definitions
    t_resolution: Mapped[float | None] = mapped_column(Float, nullable=True)
    em_res_power: Mapped[float | None] = mapped_column(Float, nullable=True)
    o_ucd: Mapped[str | None] = mapped_column(String, nullable=True)
    pol_states: Mapped[str | None] = mapped_column(String, nullable=True)
    pol_xel: Mapped[str | None] = mapped_column(String, nullable=True)
    category: Mapped[str | None] = mapped_column(String(50), nullable=True)  # Enum
    priority: Mapped[int | None] = mapped_column(Integer, nullable=True)
    tracking_type: Mapped[str | None] = mapped_column(String(50), nullable=True)  # Enum

    instrument: Mapped["Instrument"] = relationship(
        back_populates="observations", lazy="noload"
    )
    schedule: Mapped["Schedule"] = relationship(
        back_populates="observations", lazy="noload"
    )
    footprints: Mapped[list["ObservationFootprint"]] = relationship(
        back_populates="observation", lazy="noload", cascade="all,delete"
    )

    __table_args__ = (
        # Covering index: instrument_id is a broad filter.
        # Include: status and type on index leaves to accelerate common compound filters
        Index(
            "ix_across_observation_instrument_created_id",
            "instrument_id",
            desc("created_on"),
            desc("id"),
            postgresql_include=["status", "type"],
        ),
        # Covering index: status is a broad filter.
        # Include: type and instrument_id on index leaves to accelerate common compound filters
        Index(
            "ix_across_observation_status_created_id",
            "status",
            desc("created_on"),
            desc("id"),
            postgresql_include=["instrument_id", "type"],
        ),
        # Plain composite indexes for remaining filter columns.
        Index(
            "ix_across_observation_type_created_id",
            "type",
            desc("created_on"),
            desc("id"),
        ),
        Index(
            "ix_across_observation_date_range_end_created_id",
            "date_range_end",
            desc("created_on"),
            desc("id"),
        ),
        Index(
            "ix_across_observation_date_range_begin_created_id",
            "date_range_begin",
            desc("created_on"),
            desc("id"),
        ),
        Index(
            "ix_across_observation_min_wavelength_created_id",
            "min_wavelength",
            desc("created_on"),
            desc("id"),
        ),
        Index(
            "ix_across_observation_max_wavelength_created_id",
            "max_wavelength",
            desc("created_on"),
            desc("id"),
        ),
        Index(
            "ix_across_observation_depth_value_created_id",
            "depth_value",
            desc("created_on"),
            desc("id"),
        ),
        Index(
            "ix_across_observation_depth_unit_created_id",
            "depth_unit",
            desc("created_on"),
            desc("id"),
        ),
        # Default sort composite — created_on + id for no-filter pagination
        Index(
            "ix_across_observation_created_on_id",
            desc("created_on"),
            desc("id"),
        ),
    )


class ObservationFootprint(Base):
    __tablename__ = "observation_footprint"

    observation_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey(Observation.id)
    )
    polygon: Mapped[WKBElement] = mapped_column(
        Geography("POLYGON", srid=4326, spatial_index=True), nullable=False
    )

    observation: Mapped["Observation"] = relationship(
        back_populates="footprints", lazy="selectin"
    )

    __table_args__ = (
        Index("idx_observation_footprint_polygon", "polygon", postgresql_using="gist"),
        Index("ix_observation_footprint_observation_id", "observation_id"),
    )


class TLE(Base):
    __tablename__ = "tle"

    norad_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    epoch: Mapped[datetime] = mapped_column(DateTime, nullable=False, primary_key=True)
    satellite_name: Mapped[str] = mapped_column(String(69), nullable=False)
    tle1: Mapped[str] = mapped_column(String(69), nullable=False)
    tle2: Mapped[str] = mapped_column(String(69), nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "epoch", "norad_id", name="uq_epoch_norad_id"
        ),  # Enforce uniqueness
    )


class Constraint(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "constraint"

    constraint_type: Mapped[str] = mapped_column(String(50), nullable=False)
    constraint_parameters: Mapped[dict] = mapped_column(JSON, nullable=False)

    instruments: Mapped[list["Instrument"]] = relationship(
        secondary=instrument_constraint,
        back_populates="constraints",
        lazy="selectin",
    )


class BrokerEvent(Base, CreatableMixin):
    __tablename__ = "broker_event"

    event_datetime: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    type: Mapped[str] = mapped_column(String(20), nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    broker_alerts: Mapped[list["BrokerAlert"]] = relationship(
        back_populates="broker_event", lazy="selectin", cascade="all,delete"
    )
    localizations: Mapped[list["Localization"]] = relationship(
        back_populates="broker_event", lazy="selectin", cascade="all,delete"
    )


class BrokerAlert(Base, CreatableMixin):
    __tablename__ = "broker_alert"

    payload: Mapped[dict] = mapped_column(JSON, nullable=False)
    checksum: Mapped[str] = mapped_column(String(128), nullable=False)
    status: Mapped[str] = mapped_column(String(50), nullable=False)
    broker_name: Mapped[str] = mapped_column(String(50), nullable=False)
    data_source: Mapped[str] = mapped_column(String(100), nullable=False)
    external_event_id: Mapped[str] = mapped_column(String(100), nullable=False)
    broker_received_on: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    broker_event_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey(BrokerEvent.id)
    )
    broker_event: Mapped["BrokerEvent"] = relationship(
        back_populates="broker_alerts", lazy="selectin", cascade="all,delete"
    )
    localizations: Mapped[list["Localization"]] = relationship(
        back_populates="broker_alert", lazy="selectin", cascade="all,delete"
    )


class Localization(Base, CreatableMixin):
    __tablename__ = "localization"

    ra: Mapped[float | None] = mapped_column(REAL(), nullable=True)
    dec: Mapped[float | None] = mapped_column(REAL(), nullable=True)
    probability_enclosed: Mapped[float | None] = mapped_column(REAL(), nullable=True)
    contours: Mapped[list["LocalizationContour"] | None] = relationship(
        secondary=localization_localization_contour,
        back_populates="localization",
        lazy="selectin",
        cascade="all,delete",
    )
    broker_alert_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey(BrokerAlert.id)
    )
    broker_event_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey(BrokerEvent.id)
    )
    broker_event: Mapped["BrokerEvent"] = relationship(
        back_populates="localizations", lazy="selectin", cascade="all,delete"
    )
    broker_alert: Mapped["BrokerAlert"] = relationship(
        back_populates="localizations", lazy="selectin", cascade="all,delete"
    )


class LocalizationContour(Base):
    __tablename__ = "localization_contour"

    contour: Mapped[WKBElement] = mapped_column(
        Geography("POLYGON", srid=4326, spatial_index=True), nullable=False
    )
    localization: Mapped["Localization"] = relationship(
        secondary=localization_localization_contour,
        back_populates="contours",
        lazy="selectin",
    )

    __table_args__ = (
        Index("idx_localization_contour_contour", "contour", postgresql_using="gist"),
    )


class ObservingProposal(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "observing_proposal"

    name: Mapped[str] = mapped_column(String(), nullable=False)
    code: Mapped[str] = mapped_column(String(128), nullable=False)

    observation_requests: Mapped[list["ObservationRequest"]] = relationship(
        back_populates="observing_proposal", lazy="selectin"
    )


class ObservationRequest(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "observation_request"

    status: Mapped[str] = mapped_column(String(50), nullable=False, index=True)  # Enum
    status_reason: Mapped[str | None] = mapped_column(String(), nullable=True)
    science_justification: Mapped[str] = mapped_column(String(), nullable=False)
    object_ra: Mapped[float] = mapped_column(Float, nullable=False)
    object_dec: Mapped[float] = mapped_column(Float, nullable=False)
    object_position_error: Mapped[float | None] = mapped_column(Float, nullable=True)
    object_position: Mapped[WKBElement] = mapped_column(
        Geography("POINT", srid=4326), nullable=False
    )
    object_name: Mapped[str] = mapped_column(String(100), nullable=False)
    object_brightness: Mapped[float] = mapped_column(Float, nullable=False)
    object_brightness_unit: Mapped[str] = mapped_column(
        String(25), nullable=False
    )  # Depth Unit Enum
    date_range_begin: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, index=True
    )
    date_range_end: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True, index=True
    )
    exposure_time: Mapped[float] = mapped_column(Float, nullable=False)
    proposal_id: Mapped[uuid.UUID | None] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey(ObservingProposal.id),
        nullable=True,
        index=True,
    )
    parent_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("observation_request.id"),
        nullable=False,
        index=True,
    )
    anonymize: Mapped[bool] = mapped_column(Boolean, default=True)
    instrument_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("instrument.id"), nullable=False, index=True
    )
    instrument_configuration: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    is_too: Mapped[bool] = mapped_column(Boolean, default=False)
    priority: Mapped[int] = mapped_column(Integer, nullable=True)

    observing_proposal: Mapped["ObservingProposal"] = relationship(
        back_populates="observation_requests", lazy="selectin"
    )
    instrument: Mapped["Instrument"] = relationship(
        back_populates="observation_requests", lazy="selectin"
    )
    submitted_by_user: Mapped["User"] = relationship(
        primaryjoin="ObservationRequest.created_by_id == User.id",
        foreign_keys="User.id",
        lazy="selectin",
    )
    submitted_by: AssociationProxy[str] = association_proxy(
        target_collection="submitted_by_user", attr="full_name"
    )
    proper_motion_ra: Mapped[float] = mapped_column(Float, nullable=False)
    proper_motion_dec: Mapped[float] = mapped_column(Float, nullable=False)
    proper_motion_epoch: Mapped[str] = mapped_column(String(16), nullable=False)

    __table_args__ = (
        Index(
            "ix_across_observation_request_object_position",
            "object_position",
            postgresql_using="gist",
        ),
        Index(
            "ix_across_observation_request_date_range",
            "date_range_begin",
            "date_range_end",
        ),
    )


class Setting(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "setting"

    name: Mapped[str] = mapped_column(String(100), nullable=False)
    display_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)
    type: Mapped[str] = mapped_column(String(50), nullable=False)

    instruments: Mapped[list["InstrumentSetting"]] = relationship(
        back_populates="setting", lazy="selectin", cascade="all,delete"
    )
    telescopes: Mapped[list["TelescopeSetting"]] = relationship(
        back_populates="setting", lazy="selectin", cascade="all,delete"
    )


class InstrumentSetting(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "instrument_setting"

    instrument_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("instrument.id"), primary_key=True
    )
    setting_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("setting.id"), primary_key=True
    )
    value: Mapped[str] = mapped_column(String(100), nullable=False)

    instrument: Mapped["Instrument"] = relationship(
        back_populates="settings", lazy="selectin"
    )
    setting: Mapped["Setting"] = relationship(
        back_populates="instruments", lazy="selectin"
    )


class TelescopeSetting(Base, CreatableMixin, ModifiableMixin):
    __tablename__ = "telescope_setting"

    telescope_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("telescope.id"), primary_key=True
    )
    setting_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("setting.id"), primary_key=True
    )
    value: Mapped[str] = mapped_column(String(100), nullable=False)

    telescope: Mapped["Telescope"] = relationship(
        back_populates="settings", lazy="selectin"
    )
    setting: Mapped["Setting"] = relationship(
        back_populates="telescopes", lazy="selectin"
    )
