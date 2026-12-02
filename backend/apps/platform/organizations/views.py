from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import OrganizationCreateSerializer
from .services.bootstrap import bootstrap_organization


class OrganizationCreateView(APIView):
    permission_classes = [
        IsAuthenticated,
    ]

    def post(self, request):
        serializer = OrganizationCreateSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        result = bootstrap_organization(
            name=serializer.validated_data["name"],
            slug=serializer.validated_data["slug"],
            creator=request.user,
        )

        return Response(
            {
                "success": True,
                "data": {
                    "organization": {
                        "id": str(
                            result.organization.id
                        ),
                        "name": (
                            result.organization.name
                        ),
                        "slug": (
                            result.organization.slug
                        ),
                    },
                    "membership": {
                        "id": str(
                            result.membership.id
                        ),
                        "is_active": (
                            result.membership.is_active
                        ),
                    },
                    "role": {
                        "code": result.owner_role.code,
                        "name": result.owner_role.name,
                    },
                },
            },
            status=status.HTTP_201_CREATED,
        )