from django.db import models


class DealershipRolePermissionsChoices(models.TextChoices):
    CAN_CREATE_LISTING = "can_create_listing"
    CAN_UPDATE_LISTING = "can_update_listing"
    CAN_DELETE_LISTING = "can_delete_listing"
    CAN_VIEW_STATISTICS = "can_view_statistics"
    CAN_MANAGE_MEMBERS = "can_manage_members"
    CAN_MANAGE_ROLES = "can_manage_roles"