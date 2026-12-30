import uuid

from across_server.db.models import GroupRole, Permission

from ..versions import (
    _2025_05_06_1129_043885e1cd78_permissions_and_roles_data as data,
)
from .groups import chum_bucket_group, treedome_space_group

treedome_group_admin = GroupRole(
    id=uuid.UUID("6e53bc64-830a-4daa-a159-bdf2097a8516"),
    name="Treedome Group Admin",
    permissions=[
        Permission(id=data.permission_data["group:all:write"], name="group:all:write"),
    ],
    group=treedome_space_group,
)

treedome_schedule_operations = GroupRole(
    id=uuid.UUID("cf0675ba-6b40-4539-a2ff-715e3e097db2"),
    name="Schedule Operations",
    permissions=[
        Permission(
            id=data.permission_data["group:schedule:write"], name="group:schedule:write"
        )
    ],
    group=treedome_space_group,
)

chum_bucket_group_admin = GroupRole(
    id=uuid.UUID("b0852d52-c50a-44a8-8a06-1ca3bea1d8e7"),
    name="Chum Bucket Group Admin",
    permissions=[
        Permission(id=data.permission_data["group:all:write"], name="group:all:write"),
    ],
    group=chum_bucket_group,
)

group_roles = [
    treedome_group_admin,
    treedome_schedule_operations,
    chum_bucket_group_admin,
]
