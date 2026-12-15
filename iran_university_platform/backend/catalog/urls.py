from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
router=DefaultRouter()
router.register('universities',UniversityViewSet,basename='university')
router.register('countries',CountryViewSet)
router.register('cities',CityViewSet)
router.register('fields',FieldViewSet)
router.register('degrees',DegreeViewSet)
router.register('exchange-rates',ExchangeViewSet)
router.register('services',ServiceViewSet)
urlpatterns=[
 path('',include(router.urls)),
 path('consultations/',consultation_create),
 path('assistant/',ai_assistant),
]
