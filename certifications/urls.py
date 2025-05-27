from django.urls import path
from certifications.views.create import CertificationCreateView
from certifications.views.delete import CertificationDeleteView
from certifications.views.edit import CertificationUpdateView
from certifications.views.get import (CertificationDetailView,
                                      CertificateDownloadView)

urlpatterns = [
    # path("certificate/", CertificationListView.as_view(), name='certifications-list'),
    path(
        "certificate/<str:name>/<str:id>/",
        CertificationDetailView.as_view(),
        name="certifications-detail",
    ),
    path(
        "certificate/create/",
        CertificationCreateView.as_view(),
        name="certifications-create",
    ),
    path(
        "certificate/update/<int:id>/",
        CertificationUpdateView.as_view(),
        name="certifications-update",
    ),
    path(
        "certificate/delete/<int:id>/",
        CertificationDeleteView.as_view(),
        name="certifications-delete",
    ),
    path('download/certificate/<str:filename>/<str:displayname>', CertificateDownloadView.as_view(), name='download_certificate')
]
