
from pathlib import Path
from rest_framework import serializers
from .models import Invoice


class InvoiceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Invoice
        fields = '__all__'
        read_only_fields = [
            'id',
            'vendor_name',
            'vendor_tax_id',
            'invoice_number',
            'invoice_date',
            'due_date',
            'subtotal',
            'tax_amount',
            'total_amount',
            'currency',
            'line_items',
            'confidence_scores',
            'ai_extraction_data',
            'validation_issues',
            'status',
            'is_duplicate',
            'duplicate_of',
            'reviewed_at',
            'uploaded_at',
            'updated_at',
            'extracted_text',
            'extraction_method',
        ]

    def validate_file(self, value):
        allowed_extensions = ['.pdf', '.jpg', '.jpeg', '.png']
        extension = Path(value.name).suffix.lower()

        if extension not in allowed_extensions:
            raise serializers.ValidationError(
                "Only PDF, JPG, JPEG and PNG files are allowed."
            )

        if value.size > 10 * 1024 * 1024:
            raise serializers.ValidationError(
                "File size must not exceed 10 MB."
            )

        header = value.read(1024)
        value.seek(0)

        valid_pdf = header.startswith(b'%PDF-')
        valid_jpg = header.startswith(b'\xff\xd8\xff')
        valid_png = header.startswith(b'\x89PNG\r\n\x1a\n')

        valid_signatures = {
            '.pdf': valid_pdf,
            '.jpg': valid_jpg,
            '.jpeg': valid_jpg,
            '.png': valid_png,
        }

        if not valid_signatures.get(extension, False):
            raise serializers.ValidationError(
                "The file content does not match its extension."
            )

        return value
