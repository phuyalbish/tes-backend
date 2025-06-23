from django.urls import path
from visits.views import VisitCreateOrUpdateView, VisitGetView

urlpatterns = [
    path("visit-count/", VisitCreateOrUpdateView.as_view(), name="visit-count"),
    path("visit-count/get/", VisitGetView.as_view(), name="visit-count-get"),
]
