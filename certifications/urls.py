from django.urls import path

from certifications.views.create import CertificationCreateView
from certifications.views.delete import CertificationDeleteView
from certifications.views.edit import CertificationUpdateView
from certifications.views.get import (CertificationDetailView,
                                      CertificationListView)

urlpatterns = [
    # path("certificate/", CertificationListView.as_view(), name='certifications-list'),
    path(
        "certificate/<str:name>/<str:certificate_id>/",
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
]
