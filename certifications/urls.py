from django.urls import path
from certifications.views.create import CertificationCreateView
from certifications.views.edit import CertificationUpdateView
from certifications.views.get import CertificationListView, CertificationDetailView
from certifications.views.delete import CertificationDeleteView

urlpatterns = [
    path("certification/", CertificationListView.as_view(), name='certifications-list'),
    path("certification/<int:certification_id>/", CertificationDetailView.as_view(), name='certifications-detail'),
    path("certification/create/", CertificationCreateView.as_view(), name='certifications-create'),
    path("certification/update/<int:certification_id>/", CertificationUpdateView.as_view(), name='certifications-update'),
    path("certification/delete/<int:certification_id>/", CertificationDeleteView.as_view(), name='certifications-delete'),
]