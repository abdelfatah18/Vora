import uuid

from django.conf import settings
from django.db import models


class Organization(models.Model):
    """
    A tenant/company inside Vora.
    """

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    name = models.CharField(
        max_length=255,
    )

    slug = models.SlugField(
        max_length=255,
        unique=True,
    )

    is_active = models.BooleanField(
        default=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        db_table = "organizations"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Membership(models.Model):
    """
    Connects a User to an Organization.

    Roles and permissions are assigned separately
    through the RBAC models.
    """

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="memberships",
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="memberships",
    )

    is_active = models.BooleanField(
        default=True,
    )

    joined_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        db_table = "organization_memberships"
        ordering = ["joined_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["organization", "user"],
                name="unique_organization_user_membership",
            ),
        ]

        indexes = [
            models.Index(
                fields=["organization", "is_active"],
                name="membership_org_active_idx",
            ),
            models.Index(
                fields=["user", "is_active"],
                name="membership_user_active_idx",
            ),
        ]

    def __str__(self):
        return f"{self.user.email} -> {self.organization.name}"


class Permission(models.Model):
    """
    A single atomic permission in Vora.
    """

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    code = models.CharField(
        max_length=150,
        unique=True,
    )

    name = models.CharField(
        max_length=255,
    )

    description = models.TextField(
        blank=True,
    )

    module = models.CharField(
        max_length=100,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        db_table = "permissions"
        ordering = ["module", "code"]

    def __str__(self):
        return self.code


class Role(models.Model):
    """
    A collection of permissions.

    Roles are organization-specific.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    organization = models.ForeignKey(
                Organization,
                on_delete=models.CASCADE,
                related_name="roles",
            )

    code = models.CharField(
    max_length=100,
    null=True,
    blank=True,
)

    name = models.CharField(max_length=100)

    description = models.TextField(
        blank=True,
    )

    is_system_role = models.BooleanField(
        default=False,
    )

    is_active = models.BooleanField(
        default=True,
    )

    permissions = models.ManyToManyField(
        Permission,
        related_name="roles",
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        db_table = "roles"
        ordering = ["name"]

        constraints = [
    models.UniqueConstraint(
        fields=["organization", "name"],
        name="unique_organization_role_name",
    ),
    models.UniqueConstraint(
        fields=["organization", "code"],
        name="unique_organization_role_code",
    ),
     ]

        indexes = [
            models.Index(
                fields=["organization", "is_active"],
                name="role_org_active_idx",
            ),
        ]

    def __str__(self):
        return f"{self.organization.name} - {self.name}"


class MembershipRole(models.Model):
    """
    Assigns a Role to a Membership.

    This means a user receives a role
    specifically inside an organization.
    """

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    membership = models.ForeignKey(
        Membership,
        on_delete=models.CASCADE,
        related_name="role_assignments",
    )

    role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        related_name="membership_assignments",
    )

    assigned_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        db_table = "membership_roles"
        ordering = ["assigned_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["membership", "role"],
                name="unique_membership_role",
            ),
        ]

        indexes = [
            models.Index(
                fields=["membership", "role"],
                name="membership_role_lookup_idx",
            ),
        ]

    def __str__(self):
        return (
            f"{self.membership.user.email} - "
            f"{self.role.name}"
        )