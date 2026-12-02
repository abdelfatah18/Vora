from django.test import TestCase
from rest_framework.test import APIRequestFactory, force_authenticate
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
from apps.platform.organizations.views import (
    OrganizationCreateView,
)


class OrganizationAPITests(TestCase):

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
            email="api@example.com",
            password="TestPassword123!",
        )

        self.factory = APIRequestFactory()

    def test_authenticated_user_can_create_organization(self):
        request = self.factory.post(
            "/api/v1/organizations/",
            {
                "name": "API Trading Company",
                "slug": "api-trading-company",
            },
            format="json",
        )

        force_authenticate(request, user=self.user)

        response = OrganizationCreateView.as_view()(
            request
        )

        self.assertEqual(
            response.status_code,
            201,
        )

        organization = Organization.objects.get(
            slug="api-trading-company"
        )

        self.assertEqual(
            organization.name,
            "API Trading Company",
        )

    def test_created_organization_has_owner_membership(self):
        request = self.factory.post(
            "/api/v1/organizations/",
            {
                "name": "Owner API Company",
                "slug": "owner-api-company",
            },
            format="json",
        )

        force_authenticate(request, user=self.user)

        response = OrganizationCreateView.as_view()(
            request
        )

        self.assertEqual(
            response.status_code,
            201,
        )

        organization = Organization.objects.get(
            slug="owner-api-company"
        )

        membership = Membership.objects.get(
            organization=organization,
            user=self.user,
        )

        self.assertTrue(
            membership.is_active
        )

        owner_role = Role.objects.get(
            organization=organization,
            code="owner",
        )

        self.assertTrue(
            MembershipRole.objects.filter(
                membership=membership,
                role=owner_role,
            ).exists()
        )

    def test_created_organization_has_all_default_roles(self):
        request = self.factory.post(
            "/api/v1/organizations/",
            {
                "name": "Roles API Company",
                "slug": "roles-api-company",
            },
            format="json",
        )

        force_authenticate(request, user=self.user)

        response = OrganizationCreateView.as_view()(
            request
        )

        self.assertEqual(
            response.status_code,
            201,
        )

        organization = Organization.objects.get(
            slug="roles-api-company"
        )

        roles = Role.objects.filter(
            organization=organization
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

    def test_duplicate_slug_is_rejected(self):
        Organization.objects.create(
            name="Existing Company",
            slug="existing-company",
        )

        request = self.factory.post(
            "/api/v1/organizations/",
            {
                "name": "Another Company",
                "slug": "existing-company",
            },
            format="json",
        )

        force_authenticate(request, user=self.user)

        response = OrganizationCreateView.as_view()(
            request
        )

        self.assertEqual(
            response.status_code,
            400,
        )

        self.assertIn(
            "slug",
            response.data,
        )

    def test_empty_name_is_rejected(self):
        request = self.factory.post(
            "/api/v1/organizations/",
            {
                "name": "",
                "slug": "empty-name-company",
            },
            format="json",
        )

        force_authenticate(request, user=self.user)

        response = OrganizationCreateView.as_view()(
            request
        )

        self.assertEqual(
            response.status_code,
            400,
        )

        self.assertIn(
            "name",
            response.data,
        )