
from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID

from django.contrib.auth.base_user import AbstractBaseUser

from .models import Membership, Organization


@dataclass(frozen=True)
class TenantContext:
    """
    Represents the organization context for the current request.
    """

    organization: Organization
    membership: Membership
    user: AbstractBaseUser


def resolve_tenant_context(
    user: AbstractBaseUser,
    organization_id: str,
) -> TenantContext:
    """
    Resolve and validate the organization context
    for an authenticated user.
    """

    if not user.is_authenticated:
        raise PermissionError("Authentication is required.")

    try:
        organization_uuid = UUID(str(organization_id))
    except (TypeError, ValueError):
        raise PermissionError("Invalid organization ID.")

    try:
        membership = (
            Membership.objects
            .select_related("organization")
            .get(
                user=user,
                organization_id=organization_uuid,
                is_active=True,
            )
        )
    except Membership.DoesNotExist:
        raise PermissionError(
            "You are not an active member of this organization."
        )

    organization = membership.organization

    if not organization.is_active:
        raise PermissionError(
            "This organization is not active."
        )

    return TenantContext(
        organization=organization,
        membership=membership,
        user=user,
    )

