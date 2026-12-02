
import uuid

from django.db import models

from apps.platform.organizations.models import Organization


class Customer(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="customers",
    )

    customer_code = models.CharField(
        max_length=50,
    )

    name = models.CharField(
        max_length=255,
    )

    customer_type = models.CharField(
        max_length=20,
        choices=[
            ("company", "Company"),
            ("individual", "Individual"),
        ],
        default="company",
    )

    email = models.EmailField(
        blank=True,
    )

    phone = models.CharField(
        max_length=50,
        blank=True,
    )

    tax_number = models.CharField(
        max_length=100,
        blank=True,
    )

    address = models.TextField(
        blank=True,
    )

    credit_limit = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0,
    )

    payment_terms_days = models.PositiveIntegerField(
        default=0,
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
        db_table = "customers"
        ordering = ["name"]

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "organization",
                    "customer_code",
                ],
                name="unique_organization_customer_code",
            ),
        ]

        indexes = [
            models.Index(
                fields=[
                    "organization",
                    "is_active",
                ],
                name="customer_org_active_idx",
            ),
            models.Index(
                fields=[
                    "organization",
                    "name",
                ],
                name="customer_org_name_idx",
            ),
        ]

    def __str__(self):
        return f"{self.customer_code} - {self.name}"