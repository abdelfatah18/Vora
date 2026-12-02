from __future__ import annotations

from django.db.models import QuerySet

from ..models import Membership, Permission, Role


def get_user_membership(
    user,
    organization_id,
) -> Membership | None:
    """
    Return the active membership of a user
    inside a specific organization.
    """

    return (
        Membership.objects
        .filter(
            user=user,
            organization_id=organization_id,
            is_active=True,
            organization__is_active=True,
        )
        .first()
    )


def get_membership_roles(
    membership: Membership,
) -> QuerySet[Role]:
    """
    Return all active roles assigned to a membership.
    """

    return (
        Role.objects
        .filter(
            membership_assignments__membership=membership,
            is_active=True,
        )
        .distinct()
    )


def get_membership_permissions(
    membership: Membership,
) -> QuerySet[Permission]:
    """
    Return all permissions granted through
    the membership's active roles.
    """

    return (
        Permission.objects
        .filter(
            roles__membership_assignments__membership=membership,
            roles__is_active=True,
        )
        .distinct()
    )


def user_has_permission(
    user,
    organization_id,
    permission_code: str,
) -> bool:
    """
    Check whether a user has a specific permission
    inside a specific organization.
    """

    if not user.is_authenticated:
        return False

    return get_membership_permissions(
        membership=get_user_membership(
            user=user,
            organization_id=organization_id,
        )
    ).filter(
        code=permission_code,
    ).exists()