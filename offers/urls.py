from django.urls import path

from .views import OfferCreateView, OfferListView, OfferDetailView

urlpatterns = [
    path("offers/create/", OfferCreateView.as_view(), name="offer-create"),
    path("offers/", OfferListView.as_view(), name="offer-list"),
    path("offers/<int:pk>/", OfferDetailView.as_view(), name="offer-detail"),
]