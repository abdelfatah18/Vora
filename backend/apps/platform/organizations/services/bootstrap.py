from __future__ import annotations

from dataclasses import dataclass

from django.db import transaction

from apps.platform.identity.models import User

from ..constants.roles import ROLE_CATALOG
from ..models import (
    Membership,
    MembershipRole,
    Organization,
    Permission,
    Role,
)


@dataclass(frozen=True)
class OrganizationBootstrapResult:
    organization: Organization
    membership: Membership
    owner_role: Role


@transaction.atomic
def bootstrap_organization(
    *,
    name: str,
    slug: str,
    creator: User,
) -> OrganizationBootstrapResult:
    """
    Create and initialize a new Vora organization.

    The creator becomes an active member and receives
    the default Owner role.
    """

    organization = Organization.objects.create(
        name=name,
        slug=slug,
        is_active=True,
    )

    roles_by_code: dict[str, Role] = {}

    for role_data in ROLE_CATALOG:
        role = Role.objects.create(
            organization=organization,
            code=role_data["code"],
            name=role_data["name"],
            description=role_data["description"],
            is_system_role=True,
            is_active=True,
        )

        permission_codes = role_data["permissions"]

        permissions = Permission.objects.filter(
            code__in=permission_codes
        )

        found_codes = set(
            permissions.values_list(
                "code",
                flat=True,
            )
        )

        missing_codes = (
            set(permission_codes) - found_codes
        )

        if missing_codes:
            missing = ", ".join(
                sorted(missing_codes)
            )

            raise ValueError(
                f"Missing permissions for role "
                f"'{role.code}': {missing}"
            )

        role.permissions.set(permissions)

        roles_by_code[role.code] = role

    membership = Membership.objects.create(
        organization=organization,
        user=creator,
        is_active=True,
    )

    owner_role = roles_by_code["owner"]

    MembershipRole.objects.create(
        membership=membership,
        role=owner_role,
    )

    return OrganizationBootstrapResult(
        organization=organization,
        membership=membership,
        owner_role=owner_role,
    )