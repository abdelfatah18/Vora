from django.core.management.base import BaseCommand
from django.db import transaction

from apps.platform.organizations.constants.roles import ROLE_CATALOG
from apps.platform.organizations.models import (
    Organization,
    Permission,
    Role,
)


class Command(BaseCommand):
    help = "Create and synchronize Vora's default organization roles."

    @transaction.atomic
    def handle(self, *args, **options):
        organizations = Organization.objects.all()

        if not organizations.exists():
            self.stdout.write(
                self.style.WARNING(
                    "No organizations found. Nothing to seed."
                )
            )
            return

        created_count = 0
        updated_count = 0
        adopted_count = 0

        for organization in organizations:
            self.stdout.write(
                f"Synchronizing roles for: {organization.name}"
            )

            for role_data in ROLE_CATALOG:
                role_code = role_data["code"]
                role_name = role_data["name"]

                # 1. Find the role by its stable system code.
                role = (
                    Role.objects
                    .filter(
                        organization=organization,
                        code=role_code,
                    )
                    .first()
                )

                created = False
                adopted = False

                # 2. If it does not exist, try to adopt a legacy
                #    system role that has no code yet.
                if role is None:
                    role = (
                        Role.objects
                        .filter(
                            organization=organization,
                            name=role_name,
                            code__isnull=True,
                            is_system_role=True,
                        )
                        .first()
                    )

                    if role is not None:
                        adopted = True

                # 3. Create the role if neither a current nor
                #    legacy role exists.
                if role is None:
                    role = Role.objects.create(
                        organization=organization,
                        code=role_code,
                        name=role_name,
                        description=role_data["description"],
                        is_system_role=True,
                        is_active=True,
                    )

                    created = True

                else:
                    role.code = role_code
                    role.name = role_name
                    role.description = role_data["description"]
                    role.is_system_role = True
                    role.is_active = True
                    role.save(
                        update_fields=[
                            "code",
                            "name",
                            "description",
                            "is_system_role",
                            "is_active",
                            "updated_at",
                        ]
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

                if created:
                    created_count += 1
                elif adopted:
                    adopted_count += 1
                    updated_count += 1
                else:
                    updated_count += 1

        total_roles = Role.objects.count()

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS(
                "Role catalog synchronized successfully."
            )
        )
        self.stdout.write(
            f"Created: {created_count}"
        )
        self.stdout.write(
            f"Adopted legacy roles: {adopted_count}"
        )
        self.stdout.write(
            f"Updated: {updated_count}"
        )
        self.stdout.write(
            f"Total roles in database: {total_roles}"
        )