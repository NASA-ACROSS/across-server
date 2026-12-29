import uuid

from across_server.db.models import Group

treedome_space_group = Group(
    id=uuid.UUID("81ea7ac1-da07-49e3-b1b7-fb08b6034c15"),
    name="Treedome Space Group",
    short_name="TSG",
)

krusty_krab_group = Group(
    id=uuid.UUID("7f7001f8-ef38-479f-9cff-c3a654920792"),
    name="Krusty Krab Group",
    short_name="KRST",
)

chum_bucket_group = Group(
    id=uuid.UUID("c7c864cf-1ef9-41bf-8345-c8ad22148b35"),
    name="Chum Bucket Group",
    short_name="CHMB",
)

groups = [treedome_space_group, krusty_krab_group, chum_bucket_group]
