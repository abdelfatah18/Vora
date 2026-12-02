from rest_framework import serializers

from .models import User


class UserMeSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "full_name",
            "is_active",
            "date_joined",
        ]
        read_only_fields = [
            "id",
            "email",
            "full_name",
            "is_active",
            "date_joined",
        ]