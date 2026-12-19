from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Invoice


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'vendor_name',
        'invoice_number',
        'total_amount',
        'status',
        'is_duplicate',
        'uploaded_at',
    )

    list_filter = (
        'status',
        'is_duplicate',
        'uploaded_at',
    )

    search_fields = (
        'vendor_name',
        'invoice_number',
    )

    readonly_fields = (
        'uploaded_at',
        'updated_at',
    )