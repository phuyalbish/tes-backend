from django.urls import path
from certifications.views.get import (CertificationDetailView,
                                      CertificateDownloadView)
urlpatterns = [
    path(
        "certificate/",
        CertificationDetailView.as_view(),
        name="certifications-detail",
    ),
    path('download/certificate/<str:filename>/<str:displayname>', CertificateDownloadView.as_view(), name='download_certificate')
]
