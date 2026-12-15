from django.core.management.base import BaseCommand
from catalog.models import Country, City, Degree


class Command(BaseCommand):
    help = "Create basic countries, common Iranian university cities and degree levels."

    def handle(self, *args, **options):
        countries = [
            ("ایران", "IR"),
            ("عراق", "IQ"),
        ]
        for name, code in countries:
            Country.objects.get_or_create(code=code, defaults={"name": name, "is_active": True})

        for name in ["تهران", "مشهد", "تبریز", "اصفهان", "شیراز"]:
            City.objects.get_or_create(name=name, defaults={"country": "ایران"})

        degrees = [
            ("کارشناسی", "البكالوريوس", "Bachelor"),
            ("کارشناسی ارشد", "الماجستير", "Master"),
            ("دکتری", "الدكتوراه", "Doctorate"),
        ]
        for fa, ar, en in degrees:
            Degree.objects.get_or_create(name_fa=fa, defaults={"name_ar": ar, "name_en": en})

        self.stdout.write(self.style.SUCCESS("Reference data created. Add verified fields and university/admission data in Django Admin."))
