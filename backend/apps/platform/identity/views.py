from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .serializers import UserMeSerializer


class LoginView(TokenObtainPairView):
    """
    Authenticate a user using email and password
    and return JWT access and refresh tokens.
    """

    permission_classes = [AllowAny]


class RefreshTokenView(TokenRefreshView):
    """
    Exchange a valid refresh token
    for a new access token.
    """

    permission_classes = [AllowAny]


class MeView(APIView):
    """
    Return the currently authenticated user.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserMeSerializer(request.user)

        return Response(
            {
                "success": True,
                "data": serializer.data,
            }
        )