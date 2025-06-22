from django.urls import path
from .views import increment_visit

urlpatterns = [
    path("visit-count/", increment_visit, name="increment-visit"),
]