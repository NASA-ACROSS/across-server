import uuid

from across_server.db.models import User

from .group_roles import (
    chum_bucket_group_admin,
    treedome_group_admin,
    treedome_schedule_operations,
)
from .groups import chum_bucket_group, krusty_krab_group, treedome_space_group
from .roles import across_admin_role
from .service_accounts import treedome_automation_service_account

dev = User(
    id=uuid.UUID("173e35fa-9544-49e8-b5b9-d04ea884defb"),
    email="dev@nasa.gov",
    username="across_dev",
    first_name="across",
    last_name="dev",
    created_by_id=None,
    modified_by_id=None,
    roles=[across_admin_role],
)

sandy = User(
    id=uuid.UUID("e2c834a4-232c-420a-985e-eb5bc59aba24"),
    email="sandy@treedome.space",
    username="SandyTheSquirrel",
    first_name="Sandy",
    last_name="Cheeks",
    created_by_id=None,
    modified_by_id=None,
    group_roles=[treedome_group_admin, treedome_schedule_operations],
    groups=[treedome_space_group],
    service_accounts=[treedome_automation_service_account],
)

spongebob = User(
    id=uuid.UUID("f34002fb-32b7-4f74-b77d-d6954eb44f37"),
    email="spongebob@krustykrab.com",
    username="SpongeBob",
    first_name="Spongebob",
    last_name="SquarePants",
    created_by_id=None,
    modified_by_id=None,
    group_roles=[treedome_schedule_operations],
    groups=[treedome_space_group, krusty_krab_group],
)

patrick = User(
    id=uuid.UUID("453f45ee-9daa-424d-a54c-86a7fc4d95ee"),
    email="patrick@bikinibottom.com",
    username="PatrickStar",
    first_name="Patrick",
    last_name="Star",
    created_by_id=None,
    modified_by_id=None,
    group_roles=[],
    groups=[],
)

plankton = User(
    id=uuid.UUID("d824c7b1-7b6d-4f47-a0b5-b55713e064fe"),
    email="plankton@chumbucket.com",
    username="Plankton",
    first_name="Plankton",
    last_name="Chum",
    created_by_id=None,
    modified_by_id=None,
    group_roles=[chum_bucket_group_admin],
    groups=[chum_bucket_group],
)

krabs = User(
    id=uuid.UUID("0f447a1b-8057-4d59-8525-c0dac89f9e66"),
    email="krabs@krustykrab.com",
    username="MrKrabs",
    first_name="Eugene",
    last_name="Krabs",
    created_by_id=None,
    modified_by_id=None,
    group_roles=[],
    groups=[krusty_krab_group],
)


users = [
    dev,
    sandy,
    spongebob,
    patrick,
    plankton,
    krabs,
]
