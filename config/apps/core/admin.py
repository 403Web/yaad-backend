from django.contrib import admin

from .models import Letter


class LetterAdmin(admin.ModelAdmin):
    model = Letter
    readonly_fields = ('id', 'created_date', 'updated_date')
    ordering = ('-created_date',)
    list_display = ('name', 'to_user', 'id', 'anonymous', 'created_date', 'updated_date')
    list_filter = ('anonymous',)
    search_fields = ('name', 'content', 'id')
    fieldsets = (
        ('USER', {'fields': ('id', 'name', 'anonymous', 'to_user')}),
        ('LETTER', {'fields': ('content',)})
    )


admin.site.register(Letter, LetterAdmin)
