from django.contrib import admin

from certifications.models import Certifications
from certifications.forms import CertificationsImageForm


class CertificationAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "training", "certified_at")
    form = CertificationsImageForm 


admin.site.register(Certifications, CertificationAdmin)