
from django.urls import path

from .views import (
    InvoiceListCreateView,
    InvoiceDetailView,
    InvoiceExtractView,
    InvoiceReviewView,
)

urlpatterns = [
    path(
        '',
        InvoiceListCreateView.as_view(),
        name='invoice-list-create'
    ),

    path(
        '<int:pk>/',
        InvoiceDetailView.as_view(),
        name='invoice-detail'
    ),

    path(
        '<int:pk>/extract/',
        InvoiceExtractView.as_view(),
        name='invoice-extract'
    ),

    path(
        '<int:pk>/review/',
        InvoiceReviewView.as_view(),
        name='invoice-review'
    ),
]
