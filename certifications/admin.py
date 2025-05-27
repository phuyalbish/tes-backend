from django.contrib import admin

from certifications.models import Certifications


class CertificationAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "training", "certified_at")



admin.site.register(Certifications, CertificationAdmin)