import datetime
import hashlib
import uuid

from across_server.core.enums import ScheduleFidelity, ScheduleStatus
from across_server.db.models import Schedule

from .telescopes import sandy_telescope
from .users import sandy

sandy_schedule = Schedule(
    id=uuid.UUID("3f8a9900-158d-4227-b689-546a37e458ba"),
    telescope=sandy_telescope,
    date_range_begin=datetime.datetime.now(),
    date_range_end=datetime.datetime.now() + datetime.timedelta(days=1),
    name="Bikini Bottom Schedule",
    status=ScheduleStatus.PLANNED.value,
    external_id="BikiniBottom_schedule_id_1234",
    fidelity=ScheduleFidelity.LOW.value,
    created_by_id=sandy.id,
    checksum=hashlib.sha512(b"Sandy's Schedule").hexdigest(),
    observation_count=1,
)

fake_fermi_lat_schedule = Schedule(
    id=uuid.uuid4(),
    # Fermi LAT telescope ID
    telescope_id=uuid.UUID("222d5f4a-8fd6-4299-a696-b3a6cb13d7bc"),
    date_range_begin=datetime.datetime.now(),
    date_range_end=datetime.datetime.now() + datetime.timedelta(days=1),
    name="FAKE FERMI LAT Schedule",
    status=ScheduleStatus.PLANNED.value,
    external_id="FAKE_FERMI_LAT_schedule_id_1234",
    fidelity=ScheduleFidelity.LOW.value,
    created_by_id=sandy.id,
    checksum=hashlib.sha512(b"FAKE FERMI LAT Schedule").hexdigest(),
    observation_count=1,
)

schedules = [sandy_schedule, fake_fermi_lat_schedule]
