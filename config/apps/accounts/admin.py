from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from django.contrib.auth import get_user_model


User = get_user_model()


class UserAdmin(DefaultUserAdmin):
    model = User
    readonly_fields = ('id', 'created_date', 'updated_date', 'last_login')
    ordering = ('-created_date',)
    list_display = ('email', 'id', 'public_ref', 'is_superuser', 'is_staff', 'created_date', 'updated_date')
    list_filter = ('is_superuser', 'is_staff')
    search_fields = ('email', 'id', 'public_ref', 'name')
    fieldsets = (
        ('AUTHENTICATION', {'fields': ('id', 'public_ref', 'email', 'name', 'password')}),
        (
            'PERMISSIONS',
            {
                'fields': (
                    'is_superuser', 'is_staff', 'groups', 'user_permissions'
                )
            }
        ),
        ('TIMESTAMPS', {'fields': ('created_date', 'updated_date', 'last_login')})
    )
    add_fieldsets = (
        (
            None,
            {
                'classes': ('wide',),
                'fields': (
                    'email', 'name', 'password1', 'password2', 'is_superuser', 'is_staff'
                )
            }
        ),
    )


admin.site.register(User, UserAdmin)
