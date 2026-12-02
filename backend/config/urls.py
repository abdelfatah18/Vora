from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path(
        "admin/",
        admin.site.urls,
    ),

    path(
        "api/v1/health/",
        include(
            "apps.platform.health.urls"
        ),
    ),

    path(
        "api/v1/auth/",
        include(
            "apps.platform.identity.urls"
        ),
    ),

    path(
        "api/v1/organizations/",
        include(
            "apps.platform.organizations.urls"
        ),
    ),
]