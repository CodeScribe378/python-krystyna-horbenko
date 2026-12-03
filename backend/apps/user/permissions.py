from rest_framework.permissions import SAFE_METHODS, BasePermission

from apps.listing.choices import StatusChoice
from apps.user.choices import AccountTypeChoice, RoleChoice


class IsSuperUser(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user  and request.user.is_authenticated and  request.user.is_superuser)

class AllowCreateOrManagerList(BasePermission):
    def has_permission(self, request, view):
        if request.method == 'POST':
            return True
        elif request.method == 'GET':
            user = request.user
            return bool(
                user.is_authenticated and
                (user.is_superuser or user.global_role == RoleChoice.MANAGER)
            )
        return False

class IsOwnerUser(BasePermission):
    def has_permission(self, request, view):
        return bool( request.user and request.user.is_authenticated)
    def has_object_permission(self, request, view, obj):
        return bool(obj == request.user)


class IsManagerUser(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.global_role == RoleChoice.MANAGER)

class AllowSafeMethods(BasePermission):
    def has_permission(self, request, view):
        return request.method in SAFE_METHODS


class IsSellerUser(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user  and request.user.is_authenticated and request.user.global_role == RoleChoice.SELLER)

class CanManageUserStatus(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.is_active and (user.global_role == RoleChoice.MANAGER or user.is_superuser))
    def has_object_permission(self, request, view, target_user):
        if request.user == target_user:
            return False
        if request.user.is_superuser:
            return True
        if request.user.global_role == RoleChoice.MANAGER:
            return target_user.global_role in (RoleChoice.BUYER, RoleChoice.SELLER)
        return False


class CanViewOrCreateListing(BasePermission):
    def has_permission(self, request, view):
        if request.method == "GET":
            return True
        return bool(request.user and request.user.is_authenticated and(
            request.user.global_role in( RoleChoice.SELLER, RoleChoice.BUYER, RoleChoice.ADMIN)))

class CanEditDescription(BasePermission):
    def has_object_permission(self, request, view, obj):
        return bool (
            obj.user == request.user and
            obj.status in [StatusChoice.ACTIVE, StatusChoice.PENDING]
        )

class CanManageMessageAboutMissingBrandOrModel(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.method == "POST":
            return bool(request.user and request.user.is_authenticated and request.user.global_role in [RoleChoice.SELLER, RoleChoice.BUYER, RoleChoice.ADMIN])
        return bool(request.user and request.user.is_authenticated and (request.user.global_role == RoleChoice.MANAGER or request.user.is_superuser))


class IsOwnerOnly(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class IsPremiumUser(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.global_role == RoleChoice.SELLER and request.user.account_profile.account_type == AccountTypeChoice.PREMIUM)


class IsOwnerAndListingActive(BasePermission):
    def has_object_permission(self, request, view, obj):
        return bool(obj.user == request.user and obj.status == StatusChoice.ACTIVE)


class CanRetrieveOrDeleteListing(BasePermission):
    def has_permission(self, request, view):
        if request.method == "GET":
            return True
        return bool(
            request.user and request.user.is_authenticated
        )
    def has_object_permission(self, request, view, obj):
        if request.method == "GET":
            if obj.status == StatusChoice.ACTIVE and obj.user.is_active:
                return True
            return bool(
                request.user.is_authenticated
                and (
                    obj.user == request.user
                    or request.user.global_role == RoleChoice.MANAGER
                    or request.user.is_superuser
                )
            )
        return bool(
            obj.user == request.user
            or request.user.global_role == RoleChoice.MANAGER
            or request.user.is_superuser
        )






