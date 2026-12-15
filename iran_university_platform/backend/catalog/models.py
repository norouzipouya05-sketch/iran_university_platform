from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator

def validate_upload_size(file):
    if file.size > 10 * 1024 * 1024:
        raise ValidationError("حداکثر حجم فایل ۱۰ مگابایت است.")


class Country(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=8, unique=True)
    is_active = models.BooleanField(default=True)
    def __str__(self): return self.name

class City(models.Model):
    name = models.CharField(max_length=120)
    country = models.CharField(max_length=80, default='ایران')
    def __str__(self): return self.name

class FieldOfStudy(models.Model):
    name_fa = models.CharField(max_length=180)
    name_ar = models.CharField(max_length=180, blank=True)
    name_en = models.CharField(max_length=180, blank=True)
    approved_equivalents = models.JSONField(default=list, blank=True)
    def __str__(self): return self.name_fa

class Degree(models.Model):
    name_fa = models.CharField(max_length=100)
    name_ar = models.CharField(max_length=100, blank=True)
    name_en = models.CharField(max_length=100, blank=True)
    def __str__(self): return self.name_fa

class University(models.Model):
    name_fa = models.CharField(max_length=200)
    name_ar = models.CharField(max_length=200, blank=True)
    name_en = models.CharField(max_length=200, blank=True)
    city = models.ForeignKey(City, on_delete=models.PROTECT, related_name='universities')
    description_fa = models.TextField(blank=True)
    description_ar = models.TextField(blank=True)
    description_en = models.TextField(blank=True)
    website_url = models.URLField(blank=True)
    logo = models.ImageField(upload_to='universities/logos/', blank=True, null=True)
    cover_image = models.ImageField(upload_to='universities/covers/', blank=True, null=True)
    contact_info = models.JSONField(default=dict, blank=True)
    facilities = models.JSONField(default=list, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name_fa

class Admission(models.Model):
    TERM_CHOICES = [('spring','بهار'),('fall','پاییز'),('summer','تابستان')]
    university = models.ForeignKey(University, on_delete=models.CASCADE, related_name='admissions')
    field = models.ForeignKey(FieldOfStudy, on_delete=models.PROTECT)
    degree = models.ForeignKey(Degree, on_delete=models.PROTECT)
    term = models.CharField(max_length=20, choices=TERM_CHOICES)
    academic_year = models.PositiveIntegerField()
    is_open = models.BooleanField(default=True)
    tuition_min = models.DecimalField(max_digits=14, decimal_places=0, null=True, blank=True)
    tuition_max = models.DecimalField(max_digits=14, decimal_places=0, null=True, blank=True)
    currency = models.CharField(max_length=12, default='IRR')
    notes = models.TextField(blank=True)
    class Meta:
        indexes = [models.Index(fields=['term','academic_year','is_open'])]
    def __str__(self): return f'{self.university} - {self.field}'

class Dormitory(models.Model):
    university = models.ForeignKey(University, on_delete=models.CASCADE, related_name='dormitories')
    available = models.BooleanField(default=False)
    cost_min = models.DecimalField(max_digits=14, decimal_places=0, null=True, blank=True)
    cost_max = models.DecimalField(max_digits=14, decimal_places=0, null=True, blank=True)
    currency = models.CharField(max_length=12, default='IRR')
    description = models.TextField(blank=True)

class BorderCrossing(models.Model):
    name = models.CharField(max_length=150)
    country = models.CharField(max_length=100, default='عراق')
    def __str__(self): return self.name

class Route(models.Model):
    university = models.ForeignKey(University, on_delete=models.CASCADE, related_name='routes')
    border = models.ForeignKey(BorderCrossing, on_delete=models.PROTECT)
    distance_km = models.PositiveIntegerField()
    ground_route = models.TextField(blank=True)
    air_route = models.TextField(blank=True)
    airports = models.JSONField(default=list, blank=True)
    flights = models.JSONField(default=list, blank=True)

class ExchangeRate(models.Model):
    base_currency = models.CharField(max_length=8, default='IRR')
    quote_currency = models.CharField(max_length=8, default='IQD')
    rate = models.DecimalField(max_digits=18, decimal_places=4)
    source = models.CharField(max_length=180, blank=True)
    observed_at = models.DateTimeField(auto_now=True)

class ServiceListing(models.Model):
    CATEGORY = [('exchange','صرافی'),('transport','حمل‌ونقل'),('student','امور دانشجویی'),
                ('translation','ترجمه'),('language','آموزش زبان')]
    category = models.CharField(max_length=20, choices=CATEGORY)
    title = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    contact = models.CharField(max_length=180, blank=True)
    is_active = models.BooleanField(default=True)

class CooperationRequest(models.Model):
    name = models.CharField(max_length=150)
    organization = models.CharField(max_length=180, blank=True)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class ConsultationRequest(models.Model):
    STATUS = [('new','جدید'),('reviewing','در حال بررسی'),('referred','ارجاع شده'),('closed','بسته شده')]
    full_name = models.CharField(max_length=180)
    nationality = models.ForeignKey(Country, on_delete=models.PROTECT, null=True, blank=True)
    preferred_language = models.CharField(max_length=8, default='ar')
    contact = models.CharField(max_length=80)
    field = models.ForeignKey(FieldOfStudy, on_delete=models.SET_NULL, null=True, blank=True)
    degree = models.ForeignKey(Degree, on_delete=models.SET_NULL, null=True, blank=True)
    preferred_city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default='new')
    assigned_representative = models.CharField(max_length=180, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class ApplicantDocument(models.Model):
    request = models.ForeignKey(ConsultationRequest, on_delete=models.CASCADE, related_name='documents')
    file = models.FileField(upload_to='applicant_documents/%Y/%m/', validators=[FileExtensionValidator(['pdf', 'jpg', 'jpeg', 'png']), validate_upload_size])
    document_type = models.CharField(max_length=100, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
