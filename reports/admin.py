from django.contrib import admin

from .models import Report


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = (
        'reference_number',
        'category',
        'status',
        'location',
        'submitted_at',
    )
    list_filter = ('status', 'category')
    search_fields = ('reference_number', 'location', 'description')
    readonly_fields = ('reference_number', 'submitted_at')
