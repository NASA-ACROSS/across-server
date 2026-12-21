import uuid
from datetime import datetime, timedelta

from across_server.db.models import Observation

from .instruments import sandy_instrument_calorimeter
from .schedules import fake_fermi_lat_schedule, sandy_schedule

sandy_observation = Observation(
    id=uuid.UUID("9ec854d3-6746-4282-94e7-c96d53251dda"),
    instrument=sandy_instrument_calorimeter,
    schedule=sandy_schedule,
    object_name="Krusty Krab",
    pointing_ra=123.456,
    pointing_dec=-78.901,
    pointing_position="POINT (123.456 -78.901)",
    date_range_begin=datetime.now(),
    date_range_end=datetime.now() + timedelta(days=1.0),
    external_observation_id="Sandy's Treedome Observations",
    object_ra=123.567,
    object_dec=-78.876,
    object_position="POINT (123.567 -78.876)",
    type="imaging",
    status="planned",
    min_wavelength=4500,
    max_wavelength=6500,
)

fake_fermi_lat_observation = Observation(
    id=uuid.uuid4(),
    # Fermi LAT instrument ID
    instrument_id=uuid.UUID("7f7b97ed-e341-476f-908b-7bad8740b31b"),
    schedule=fake_fermi_lat_schedule,
    object_name="Crab",
    pointing_ra=123.456,
    pointing_dec=-78.901,
    pointing_position="POINT (123.456 -78.901)",
    date_range_begin=datetime.now(),
    date_range_end=datetime.now() + timedelta(days=1.0),
    external_observation_id="FAKE FERMI SEEDED LAT Observation",
    object_ra=123.567,
    object_dec=-78.876,
    object_position="POINT (123.567 -78.876)",
    type="slew",
    status="planned",
    min_wavelength=4500,
    max_wavelength=6500,
)

observations = [sandy_observation, fake_fermi_lat_observation]
