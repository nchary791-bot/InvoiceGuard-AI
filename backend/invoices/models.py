
from django.db import models


class Invoice(models.Model):

    # Invoice processing and review statuses
    STATUS_CHOICES = [
        ('processing', 'Processing'),
        ('needs_review', 'Needs Review'),
        ('ready_for_review', 'Ready for Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    # Original uploaded invoice
    file = models.FileField(
        upload_to='invoices/%Y/%m/'
    )

    # Vendor information
    vendor_name = models.CharField(
        max_length=255,
        blank=True
    )

    vendor_tax_id = models.CharField(
        max_length=100,
        blank=True
    )

    # Invoice identification
    invoice_number = models.CharField(
        max_length=100,
        blank=True
    )

    invoice_date = models.DateField(
        null=True,
        blank=True
    )

    due_date = models.DateField(
        null=True,
        blank=True
    )

    # Financial information
    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    tax_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    total_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    currency = models.CharField(
        max_length=10,
        default='INR'
    )

    # Invoice line items
    line_items = models.JSONField(
        default=list,
        blank=True
    )

    # Extracted document information
    extracted_text = models.TextField(
        blank=True
    )

    extraction_method = models.CharField(
        max_length=50,
        blank=True
    )

    # AI extraction information
    confidence_scores = models.JSONField(
        default=dict,
        blank=True
    )

    ai_extraction_data = models.JSONField(
        default=dict,
        blank=True
    )

    # Verification information
    validation_issues = models.JSONField(
        default=list,
        blank=True
    )

    # Duplicate invoice detection
    is_duplicate = models.BooleanField(
        default=False
    )

    duplicate_of = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='duplicate_invoices'
    )

    # Human review information
    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='processing'
    )

    reviewed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    # Timestamps
    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['-uploaded_at']
        indexes = [
            models.Index(
                fields=['invoice_number']
            ),
            models.Index(
                fields=['vendor_name']
            ),
            models.Index(
                fields=['status']
            ),
        ]

    def __str__(self):
        return (
            f"{self.vendor_name or 'Unknown Vendor'} "
            f"- {self.invoice_number or 'No Invoice Number'}"
        )
