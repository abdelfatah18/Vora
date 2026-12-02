from django.test import TestCase
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.test import APIRequestFactory, force_authenticate
from rest_framework.views import APIView

from apps.platform.identity.models import User
from apps.platform.organizations.models import (
    Membership,
    MembershipRole,
    Organization,
    Permission,
    Role,
)
from apps.platform.organizations.permissions import (
    HasOrganizationPermission,
    HasTenantContext,
)


class RBACTestView(APIView):
    permission_classes = [
        IsAuthenticated,
        HasTenantContext,
        HasOrganizationPermission,
    ]

    required_permission = "sales.create_order"

    def get(self, request):
        return Response(
            {
                "success": True,
                "message": "Access granted.",
            }
        )


class RBACPermissionTests(TestCase):

    def setUp(self):
        self.factory = APIRequestFactory()

        self.organization = Organization.objects.create(
            name="RBAC Test Company",
            slug="rbac-test-company",
        )

        self.other_organization = Organization.objects.create(
            name="Other Test Company",
            slug="other-test-company",
        )

        self.allowed_user = User.objects.create_user(
            email="allowed@example.com",
            password="TestPassword123!",
        )

        self.denied_user = User.objects.create_user(
            email="denied@example.com",
            password="TestPassword123!",
        )

        self.non_member_user = User.objects.create_user(
            email="nonmember@example.com",
            password="TestPassword123!",
        )

        self.inactive_membership_user = User.objects.create_user(
            email="inactive-membership@example.com",
            password="TestPassword123!",
        )

        self.inactive_role_user = User.objects.create_user(
            email="inactive-role@example.com",
            password="TestPassword123!",
        )

        self.allowed_membership = Membership.objects.create(
            organization=self.organization,
            user=self.allowed_user,
            is_active=True,
        )

        self.denied_membership = Membership.objects.create(
            organization=self.organization,
            user=self.denied_user,
            is_active=True,
        )

        self.inactive_membership = Membership.objects.create(
            organization=self.organization,
            user=self.inactive_membership_user,
            is_active=False,
        )

        self.inactive_role_membership = Membership.objects.create(
            organization=self.organization,
            user=self.inactive_role_user,
            is_active=True,
        )

        self.permission = Permission.objects.create(
            code="sales.create_order",
            name="Create Sales Order",
            description="Allows creating sales orders.",
            module="Sales",
        )

        self.allowed_role = Role.objects.create(
            organization=self.organization,
            code="test_sales_manager",
            name="Test Sales Manager",
            description="Test role for RBAC.",
            is_system_role=False,
            is_active=True,
        )

        self.allowed_role.permissions.add(
            self.permission
        )

        MembershipRole.objects.create(
            membership=self.allowed_membership,
            role=self.allowed_role,
        )

        self.inactive_role = Role.objects.create(
            organization=self.organization,
            code="inactive_test_role",
            name="Inactive Test Role",
            description="Inactive test role.",
            is_system_role=False,
            is_active=False,
        )

        self.inactive_role.permissions.add(
            self.permission
        )

        MembershipRole.objects.create(
            membership=self.inactive_role_membership,
            role=self.inactive_role,
        )

    def make_request(self, user, organization):
        request = self.factory.get(
            "/api/v1/test/rbac/",
            HTTP_X_ORGANIZATION_ID=str(
                organization.id
            ),
        )

        force_authenticate(
            request,
            user=user,
        )

        return RBACTestView.as_view()(request)

    def test_user_with_permission_is_allowed(self):
        response = self.make_request(
            self.allowed_user,
            self.organization,
        )

        self.assertEqual(
            response.status_code,
            200,
        )

        self.assertEqual(
            response.data["success"],
            True,
        )

    def test_user_without_permission_is_denied(self):
        response = self.make_request(
            self.denied_user,
            self.organization,
        )

        self.assertEqual(
            response.status_code,
            403,
        )

    def test_non_member_is_denied(self):
        response = self.make_request(
            self.non_member_user,
            self.organization,
        )

        self.assertEqual(
            response.status_code,
            403,
        )

    def test_inactive_membership_is_denied(self):
        response = self.make_request(
            self.inactive_membership_user,
            self.organization,
        )

        self.assertEqual(
            response.status_code,
            403,
        )

    def test_inactive_role_is_denied(self):
        response = self.make_request(
            self.inactive_role_user,
            self.organization,
        )

        self.assertEqual(
            response.status_code,
            403,
        )

    def test_cross_tenant_access_is_denied(self):
        response = self.make_request(
            self.allowed_user,
            self.other_organization,
        )

        self.assertEqual(
            response.status_code,
            403,
        )