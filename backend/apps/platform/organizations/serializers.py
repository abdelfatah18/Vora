from rest_framework import serializers

from .models import Organization


class OrganizationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = [
            "name",
            "slug",
        ]

    def validate_name(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Organization name is required."
            )

        return value

    def validate_slug(self, value):
        value = value.strip().lower()

        if not value:
            raise serializers.ValidationError(
                "Organization slug is required."
            )

        if Organization.objects.filter(
            slug=value
        ).exists():
            raise serializers.ValidationError(
                "An organization with this slug already exists."
            )

        return value