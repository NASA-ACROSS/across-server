import uuid
from datetime import datetime, timedelta

from across_server.core.enums import DepthUnit, ObservationRequestStatus
from across_server.db.models import ObservationRequest

from .instruments import chum_bucket_instrument, sandy_instrument_calorimeter
from .observing_proposal import plankton_proposal, sandy_proposal
from .users import patrick, plankton, sandy, spongebob

krusty_krab_obsreq = ObservationRequest(
    id=uuid.UUID("6450ad6e-e185-4313-83b2-d6ed15bc11ca"),
    instrument=sandy_instrument_calorimeter,
    science_justification="Krusty Krab is being threatened by Plankton, and we need to observe it to determine the best course of action to save the business.",
    object_name="Krusty Krab",
    object_brightness=5.5,
    object_brightness_unit=DepthUnit.AB_MAG.value,
    object_ra=123.456,
    object_dec=-78.901,
    object_position="POINT (123.456 -78.901)",
    date_range_begin=datetime.now(),
    date_range_end=datetime.now() + timedelta(days=1.0),
    status=ObservationRequestStatus.ACCEPTED.value,
    status_reason="Awaiting review",
    observing_proposal=sandy_proposal,
    parent_id=uuid.UUID("6450ad6e-e185-4313-83b2-d6ed15bc11ca"),
    anonymize=False,
    is_too=True,
    exposure_time=3600.0,
    created_by_id=sandy.id,
    proper_motion_ra=0.0,
    proper_motion_dec=0.0,
    proper_motion_epoch="J2000",
)


plankton_obsreq_id = uuid.UUID("8e543265-c7e5-4de1-a9ab-ff4896986a9c")
plankton_obsreq_sandy = ObservationRequest(
    id=plankton_obsreq_id,
    instrument=sandy_instrument_calorimeter,
    science_justification="Plankton is watching the Krusty Krab closely as well for a month",
    object_name="Krusty Krab",
    object_brightness=5.5,
    object_brightness_unit=DepthUnit.AB_MAG.value,
    object_ra=123.456,
    object_dec=-78.901,
    object_position="POINT (123.456 -78.901)",
    date_range_begin=datetime.now() + timedelta(days=1),
    date_range_end=datetime.now() + timedelta(days=30),
    status=ObservationRequestStatus.REJECTED.value,
    status_reason="Plankton is not allowed to observe the Krusty Krab, but can observe other things",
    observing_proposal=plankton_proposal,
    parent_id=plankton_obsreq_id,
    anonymize=True,
    is_too=False,
    exposure_time=2_592_000.0,  # 30 days in seconds
    created_by_id=plankton.id,
    proper_motion_ra=0.0,
    proper_motion_dec=0.0,
    proper_motion_epoch="J2000",
)

plankton_obsreq_chum_id = uuid.UUID("46165d28-261b-446b-a169-d0103b55adbc")
plankton_obsreq_chum = ObservationRequest(
    id=plankton_obsreq_chum_id,
    instrument=chum_bucket_instrument,
    science_justification="Plankton is looking for the formula",
    object_name="Krusty Krab Formula",
    object_brightness=5.5,
    object_brightness_unit=DepthUnit.AB_MAG.value,
    object_ra=123.456,
    object_dec=-78.901,
    object_position="POINT (123.456 -78.901)",
    date_range_begin=datetime.now() + timedelta(days=1),
    date_range_end=datetime.now() + timedelta(days=31),
    status=ObservationRequestStatus.ACCEPTED.value,
    status_reason="Plankton will find the Krabby Patty Formula",
    observing_proposal=plankton_proposal,
    parent_id=plankton_obsreq_chum_id,
    anonymize=True,
    is_too=False,
    exposure_time=2_592_000.0,  # 30 days in seconds
    created_by_id=plankton.id,
    proper_motion_ra=0.0,
    proper_motion_dec=0.0,
    proper_motion_epoch="J2000",
)

spongebob_obsreq_id = uuid.UUID("445d3a66-57f4-478a-bbba-1a4aa8dbd189")
spongebob_obsreq = ObservationRequest(
    id=spongebob_obsreq_id,
    instrument=sandy_instrument_calorimeter,
    science_justification="The krusty krab must be watched every second!",
    object_name="Krusty Krab",
    object_brightness=5.5,
    object_brightness_unit=DepthUnit.AB_MAG.value,
    object_ra=123.456,
    object_dec=-78.901,
    object_position="POINT (123.456 -78.901)",
    date_range_begin=datetime.now(),
    date_range_end=datetime.now() + timedelta(seconds=1),
    status=ObservationRequestStatus.PENDING.value,
    status_reason="Spongebob made this in haste, and the previous observation request was already requested.",
    observing_proposal=sandy_proposal,
    parent_id=spongebob_obsreq_id,
    anonymize=False,
    is_too=False,
    exposure_time=1.0,
    created_by_id=spongebob.id,
    proper_motion_ra=0.0,
    proper_motion_dec=0.0,
    proper_motion_epoch="J2000",
)

spongebob_obsreq_id_archived = uuid.UUID("72a1a709-bfe8-474a-ba3b-a82336625b0d")
spongebob_obsreq_archived = ObservationRequest(
    id=spongebob_obsreq_id_archived,
    instrument=sandy_instrument_calorimeter,
    science_justification="The krusty krab must be watched every second!",
    object_name="Krusty Krab",
    object_brightness=5.5,
    object_brightness_unit=DepthUnit.AB_MAG.value,
    object_ra=123.456,
    object_dec=-78.901,
    object_position="POINT (123.456 -78.901)",
    date_range_begin=datetime.now(),
    date_range_end=datetime.now() + timedelta(seconds=1),
    status=ObservationRequestStatus.ARCHIVED.value,
    status_reason="Spongebob made this in haste, and the previous observation request was already completed.",
    observing_proposal=sandy_proposal,
    parent_id=spongebob_obsreq_id_archived,
    anonymize=False,
    is_too=False,
    exposure_time=3600.0,
    created_by_id=spongebob.id,
    proper_motion_ra=0.0,
    proper_motion_dec=0.0,
    proper_motion_epoch="J2000",
)

patrick_obsreq_id = uuid.UUID("871ff894-d5cb-4f7c-b1b6-81caa3e04359")
patrick_obsreq = ObservationRequest(
    id=patrick_obsreq_id,
    instrument=sandy_instrument_calorimeter,
    science_justification="Patrick wants to play with the telescope",
    object_name="Patrick likes Krabby Patties",
    object_brightness=5.5,
    object_brightness_unit=DepthUnit.AB_MAG.value,
    object_ra=123.456,
    object_dec=-78.901,
    object_position="POINT (123.456 -78.901)",
    date_range_begin=datetime.now(),
    date_range_end=datetime.now() + timedelta(minutes=10.0),
    status=ObservationRequestStatus.WARNING.value,
    status_reason="Mayonnaise is not an instrument",
    parent_id=patrick_obsreq_id,
    anonymize=False,
    is_too=False,
    exposure_time=3600.0,
    created_by_id=patrick.id,
    proper_motion_ra=0.0,
    proper_motion_dec=0.0,
    proper_motion_epoch="J2000",
)

patrick_obsreq_id_2 = uuid.uuid4()
patrick_obsreq_2 = ObservationRequest(
    id=patrick_obsreq_id_2,
    instrument=sandy_instrument_calorimeter,
    science_justification="Patrick wants to play with the telescope NOW",
    object_name="Patrick likes Krabby Patties",
    object_brightness=5.5,
    object_brightness_unit=DepthUnit.AB_MAG.value,
    object_ra=123.456,
    object_dec=-78.901,
    object_position="POINT (123.456 -78.901)",
    date_range_begin=datetime.now(),
    date_range_end=datetime.now() + timedelta(minutes=10.0),
    status=ObservationRequestStatus.WARNING.value,
    status_reason="Mayonnaise is not an instrument",
    parent_id=patrick_obsreq_id_2,
    anonymize=False,
    is_too=False,
    exposure_time=3600.0,
    created_by_id=patrick.id,
    proper_motion_ra=0.0,
    proper_motion_dec=0.0,
    proper_motion_epoch="J2000",
)

patrick_obsreq_id_3 = uuid.uuid4()
patrick_obsreq_3 = ObservationRequest(
    id=patrick_obsreq_id_3,
    instrument=sandy_instrument_calorimeter,
    science_justification="Patrick REALLY wants to play with the telescope NOW",
    object_name="Patrick likes Krabby Patties",
    object_brightness=5.5,
    object_brightness_unit=DepthUnit.AB_MAG.value,
    object_ra=123.456,
    object_dec=-78.901,
    object_position="POINT (123.456 -78.901)",
    date_range_begin=datetime.now(),
    date_range_end=datetime.now() + timedelta(minutes=10.0),
    status=ObservationRequestStatus.WARNING.value,
    status_reason="Mayonnaise is not an instrument",
    parent_id=patrick_obsreq_id_3,
    anonymize=False,
    is_too=False,
    exposure_time=3600.0,
    created_by_id=patrick.id,
    proper_motion_ra=0.0,
    proper_motion_dec=0.0,
    proper_motion_epoch="J2000",
)

observation_requests = [
    krusty_krab_obsreq,
    plankton_obsreq_sandy,
    plankton_obsreq_chum,
    spongebob_obsreq,
    spongebob_obsreq_archived,
    patrick_obsreq,
    patrick_obsreq_2,
    patrick_obsreq_3,
]
