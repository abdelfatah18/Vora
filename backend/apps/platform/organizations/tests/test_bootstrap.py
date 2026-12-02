from django.test import TestCase

from apps.platform.identity.models import User
from apps.platform.organizations.constants.permissions import (
    PERMISSION_CATALOG,
)
from apps.platform.organizations.models import (
    Membership,
    MembershipRole,
    Organization,
    Permission,
    Role,
)
from apps.platform.organizations.services.bootstrap import (
    bootstrap_organization,
)


class OrganizationBootstrapTests(TestCase):

    def setUp(self):
        # Seed the permission catalog inside the test database.
        for permission_data in PERMISSION_CATALOG:
            Permission.objects.create(
                code=permission_data["code"],
                name=permission_data["name"],
                description=permission_data["description"],
                module=permission_data["module"],
            )

        self.user = User.objects.create_user(
            email="bootstrap@example.com",
            password="TestPassword123!",
        )

    def test_bootstrap_creates_organization(self):
        result = bootstrap_organization(
            name="Bootstrap Trading Company",
            slug="bootstrap-trading-company",
            creator=self.user,
        )

        self.assertEqual(
            result.organization.name,
            "Bootstrap Trading Company",
        )

        self.assertEqual(
            result.organization.slug,
            "bootstrap-trading-company",
        )

        self.assertTrue(
            result.organization.is_active
        )

    def test_bootstrap_creates_all_default_roles(self):
        result = bootstrap_organization(
            name="Role Test Company",
            slug="role-test-company",
            creator=self.user,
        )

        roles = Role.objects.filter(
            organization=result.organization
        )

        self.assertEqual(
            roles.count(),
            7,
        )

        self.assertEqual(
            roles.filter(
                is_system_role=True
            ).count(),
            7,
        )

    def test_bootstrap_assigns_owner_role_to_creator(self):
        result = bootstrap_organization(
            name="Owner Test Company",
            slug="owner-test-company",
            creator=self.user,
        )

        membership = Membership.objects.get(
            organization=result.organization,
            user=self.user,
        )

        self.assertTrue(
            membership.is_active
        )

        owner_role = Role.objects.get(
            organization=result.organization,
            code="owner",
        )

        assignment_exists = MembershipRole.objects.filter(
            membership=membership,
            role=owner_role,
        ).exists()

        self.assertTrue(
            assignment_exists
        )

    def test_bootstrap_roles_have_permissions(self):
        result = bootstrap_organization(
            name="Permission Test Company",
            slug="permission-test-company",
            creator=self.user,
        )

        roles = Role.objects.filter(
            organization=result.organization
        )

        for role in roles:
            self.assertGreater(
                role.permissions.count(),
                0,
            )

    def test_bootstrap_is_atomic_when_permission_is_missing(self):
        Permission.objects.filter(
            code="sales.create_order"
        ).delete()

        with self.assertRaises(ValueError):
            bootstrap_organization(
                name="Atomic Test Company",
                slug="atomic-test-company",
                creator=self.user,
            )

        self.assertFalse(
            Organization.objects.filter(
                slug="atomic-test-company"
            ).exists()
        )