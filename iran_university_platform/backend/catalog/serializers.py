from rest_framework import serializers
from .models import *

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = "__all__"

class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = "__all__"

class FieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = FieldOfStudy
        fields = "__all__"

class DegreeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Degree
        fields = "__all__"

class AdmissionSerializer(serializers.ModelSerializer):
    field_name = serializers.CharField(source="field.name_fa", read_only=True)
    degree_name = serializers.CharField(source="degree.name_fa", read_only=True)
    class Meta:
        model = Admission
        fields = "__all__"

class DormitorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Dormitory
        fields = "__all__"

class RouteSerializer(serializers.ModelSerializer):
    border_name = serializers.CharField(source="border.name", read_only=True)
    class Meta:
        model = Route
        fields = "__all__"

class UniversitySerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source="city.name", read_only=True)
    admissions = AdmissionSerializer(many=True, read_only=True)
    dormitories = DormitorySerializer(many=True, read_only=True)
    routes = RouteSerializer(many=True, read_only=True)
    class Meta:
        model = University
        fields = "__all__"

class ExchangeRateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExchangeRate
        fields = "__all__"

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceListing
        fields = "__all__"

class ApplicantDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApplicantDocument
        fields = ("id", "file", "document_type", "uploaded_at")
        read_only_fields = ("id", "uploaded_at")

class ConsultationSerializer(serializers.ModelSerializer):
    documents = ApplicantDocumentSerializer(many=True, read_only=True)
    class Meta:
        model = ConsultationRequest
        fields = "__all__"
        read_only_fields = ("status", "created_at", "assigned_representative")
