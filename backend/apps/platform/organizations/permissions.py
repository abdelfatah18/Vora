from rest_framework.permissions import BasePermission

from .context import resolve_tenant_context
from .services.rbac import user_has_permission


class HasTenantContext(BasePermission):
    """
    Ensures the request has a valid active organization context.
    """

    message = "A valid organization context is required."

    def has_permission(self, request, view):
        organization_id = request.headers.get(
            "X-Organization-ID"
        )

        if not organization_id:
            self.message = (
                "X-Organization-ID header is required."
            )
            return False

        try:
            request.tenant_context = resolve_tenant_context(
                user=request.user,
                organization_id=organization_id,
            )
        except PermissionError as exc:
            self.message = str(exc)
            return False

        return True


class HasOrganizationPermission(BasePermission):
    """
    Requires a specific permission inside the
    current organization.
    """

    required_permission = None

    message = (
        "You do not have permission to perform this action "
        "in this organization."
    )

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        tenant_context = getattr(
            request,
            "tenant_context",
            None,
        )

        if tenant_context is None:
            self.message = (
                "A valid organization context is required."
            )
            return False

        permission_code = getattr(
            view,
            "required_permission",
            None,
        )

        if not permission_code:
            self.message = (
                "The endpoint does not define a required "
                "permission."
            )
            return False

        return user_has_permission(
            user=request.user,
            organization_id=tenant_context.organization.id,
            permission_code=permission_code,
        )

