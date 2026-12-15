from django.contrib import admin
from .models import (
    Country, City, FieldOfStudy, Degree, University, Admission, Dormitory,
    BorderCrossing, Route, ExchangeRate, ServiceListing, CooperationRequest,
    ConsultationRequest, ApplicantDocument,
)

class AdmissionInline(admin.TabularInline):
    model = Admission
    extra = 0
    autocomplete_fields = ("field", "degree")

class DormitoryInline(admin.TabularInline):
    model = Dormitory
    extra = 0

class RouteInline(admin.TabularInline):
    model = Route
    extra = 0
    autocomplete_fields = ("border",)

@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ("name_fa", "city", "is_active")
    list_filter = ("is_active", "city")
    search_fields = ("name_fa", "name_ar", "name_en", "city__name")
    autocomplete_fields = ("city",)
    inlines = (AdmissionInline, DormitoryInline, RouteInline)
    fieldsets = (
        ("اطلاعات پایه", {"fields": (("name_fa", "name_ar", "name_en"), "city", "website_url", "is_active")}),
        ("تصاویر", {"fields": (("logo", "cover_image"),)}),
        ("معرفی فارسی", {"fields": ("description_fa",)}),
        ("معرفی عربی و انگلیسی", {"fields": ("description_ar", "description_en"), "classes": ("collapse",)}),
        ("امکانات و اطلاعات تماس", {"fields": ("facilities", "contact_info"), "classes": ("collapse",)}),
    )

class DocumentInline(admin.TabularInline):
    model = ApplicantDocument
    extra = 0
    readonly_fields = ("uploaded_at",)

@admin.register(ConsultationRequest)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "contact", "preferred_language", "status", "created_at")
    list_filter = ("status", "preferred_language", "nationality")
    search_fields = ("full_name", "contact")
    readonly_fields = ("created_at",)
    inlines = (DocumentInline,)
    actions = ("mark_reviewing", "mark_referred", "mark_closed")

    @admin.action(description="تغییر وضعیت به در حال بررسی")
    def mark_reviewing(self, request, queryset):
        queryset.update(status="reviewing")

    @admin.action(description="ارجاع درخواست")
    def mark_referred(self, request, queryset):
        queryset.update(status="referred")

    @admin.action(description="بستن درخواست")
    def mark_closed(self, request, queryset):
        queryset.update(status="closed")

@admin.register(Admission)
class AdmissionAdmin(admin.ModelAdmin):
    list_display = ("university", "field", "degree", "term", "academic_year", "is_open", "tuition_min", "tuition_max")
    list_filter = ("term", "academic_year", "is_open", "degree")
    search_fields = ("university__name_fa", "field__name_fa")
    autocomplete_fields = ("university", "field", "degree")

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    search_fields = ("name",)

@admin.register(Degree)
class DegreeAdmin(admin.ModelAdmin):
    search_fields = ("name_fa", "name_ar", "name_en")

@admin.register(FieldOfStudy)
class FieldAdmin(admin.ModelAdmin):
    search_fields = ("name_fa", "name_ar", "name_en")

@admin.register(BorderCrossing)
class BorderAdmin(admin.ModelAdmin):
    search_fields = ("name",)

admin.site.register([
    Country, Dormitory, Route, ExchangeRate, ServiceListing,
    CooperationRequest, ApplicantDocument,
])
admin.site.site_header = "مدیریت سامانه دانشگاه‌های ایران"
admin.site.site_title = "پنل مدیریت راه دانشگاه"
admin.site.index_title = "مدیریت اطلاعات و درخواست‌ها"
