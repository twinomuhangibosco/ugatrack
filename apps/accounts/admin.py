from django.contrib import admin

from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        "username",
        "email",
        "phone_number",
        "email_verified",
        "phone_verified",
        "is_staff",
        "is_active",
    )

    list_filter = UserAdmin.list_filter + (
        "email_verified",
        "phone_verified",
    )

    search_fields = (
        "username",
        "email",
        "phone_number",
        "first_name",
        "last_name",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            "UGA-TRACK Account Information",
            {
                "fields": (
                    "phone_number",
                    "email_verified",
                    "phone_verified",
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Contact Information",
            {
                "fields": (
                    "email",
                    "phone_number",
                )
            },
        ),
    )
