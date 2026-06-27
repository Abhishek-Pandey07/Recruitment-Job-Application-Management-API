from django.urls import path
from .views import CompanyCreateView, CompanyListView, CompanyDetailView

urlpatterns = [
    path('companies/create/', CompanyCreateView.as_view(), name ='compamny-create'),
    path('companies/', CompanyListView.as_view(), name='company-list'),
    path('companies/<int:pk>/', CompanyDetailView.as_view(), name='company-detail'),
]
