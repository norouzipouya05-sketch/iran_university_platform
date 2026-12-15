from django.db.models import Q
from rest_framework import viewsets, filters, status
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.response import Response
from .models import *
from .serializers import *

class UniversityViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = UniversitySerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name_fa", "name_ar", "name_en", "city__name", "admissions__field__name_fa", "admissions__field__name_ar"]
    ordering_fields = ["name_fa", "admissions__tuition_min", "routes__distance_km"]
    def get_queryset(self):
        qs = University.objects.filter(is_active=True).select_related("city").prefetch_related(
            "admissions__field", "admissions__degree", "dormitories", "routes__border"
        )
        p = self.request.query_params
        if p.get("city"):
            qs = qs.filter(city_id=p["city"])
        if p.get("field"):
            qs = qs.filter(admissions__field_id=p["field"])
        if p.get("degree"):
            qs = qs.filter(admissions__degree_id=p["degree"])
        if p.get("term"):
            qs = qs.filter(admissions__term=p["term"])
        if p.get("year"):
            qs = qs.filter(admissions__academic_year=p["year"])
        if p.get("open") == "true":
            qs = qs.filter(admissions__is_open=True)
        if p.get("border"):
            qs = qs.filter(routes__border_id=p["border"])
        if p.get("max_distance"):
            qs = qs.filter(routes__distance_km__lte=p["max_distance"])
        ordering = p.get("ordering")
        if ordering == "tuition":
            qs = qs.order_by("admissions__tuition_min")
        elif ordering == "distance":
            qs = qs.order_by("routes__distance_km")
        return qs.distinct()

class CountryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Country.objects.filter(is_active=True).order_by("name")
    serializer_class = CountrySerializer

class CityViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = City.objects.all().order_by("name")
    serializer_class = CitySerializer
class FieldViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = FieldOfStudy.objects.all().order_by("name_fa")
    serializer_class = FieldSerializer
class DegreeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Degree.objects.all()
    serializer_class = DegreeSerializer
class ExchangeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ExchangeRate.objects.all().order_by("-observed_at")
    serializer_class = ExchangeRateSerializer
class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ServiceListing.objects.filter(is_active=True)
    serializer_class = ServiceSerializer

@api_view(["POST"])
@parser_classes([MultiPartParser, FormParser, JSONParser])
def consultation_create(request):
    serializer = ConsultationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    document_serializers = []
    for uploaded in request.FILES.getlist("documents"):
        document_serializer = ApplicantDocumentSerializer(data={"file": uploaded, "document_type": ""})
        document_serializer.is_valid(raise_exception=True)
        document_serializers.append(document_serializer)
    item = serializer.save()
    for document_serializer in document_serializers:
        document_serializer.save(request=item)
    return Response(ConsultationSerializer(item, context={"request": request}).data, status=status.HTTP_201_CREATED)

@api_view(["POST"])
def ai_assistant(request):
    question = (request.data.get("question") or "").strip()
    if not question:
        return Response({"answer": "لطفاً پرسش خود را وارد کنید."}, status=400)
    # Database-grounded retrieval: only return facts stored by admins.
    universities = University.objects.filter(is_active=True).filter(
        Q(name_fa__icontains=question) | Q(name_ar__icontains=question) |
        Q(name_en__icontains=question) | Q(city__name__icontains=question) |
        Q(admissions__field__name_fa__icontains=question)
    ).distinct().prefetch_related("admissions__field", "admissions__degree")[:5]
    if universities:
        lines = []
        for university in universities:
            lines.append(f"{university.name_fa} - {university.city.name}")
            for admission in university.admissions.all()[:4]:
                tuition = "شهریه ثبت نشده" if admission.tuition_min is None else f"شهریه از {admission.tuition_min} تا {admission.tuition_max or admission.tuition_min} {admission.currency}"
                lines.append(f"  {admission.field.name_fa}، {admission.degree.name_fa}، {admission.get_term_display()} {admission.academic_year}؛ {tuition}")
        answer = "اطلاعات ثبت‌شده مرتبط در سامانه:\n" + "\n".join(lines)
        return Response({"answer": answer, "mode": "database_grounded"})
    return Response({"answer": "در اطلاعات فعلی سامانه مورد دقیقی پیدا نکردم. لطفاً نام دانشگاه، شهر یا رشته را مشخص‌تر وارد کنید یا درخواست مشاوره ثبت کنید.", "mode": "database_grounded"})
