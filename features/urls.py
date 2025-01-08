from django.urls import path
from features.views.create import CreateFeatureView
from features.views.get import ListAllFeatureView
from features.views.update import UpdateFeatureView
from features.views.delete import DeleteFeatureView

urlpatterns = [
    path('features/', CreateFeatureView.as_view(), name="create-feature"),
    path('features/all/', ListAllFeatureView.as_view(), name="get-all-feature"),
    path('features/delete/<int: feature_id>/', UpdateFeatureView.as_view(), name="delete-feature"),
    path('features/update/<int: feature_id>/', DeleteFeatureView.as_view(), name="update-feature"),
]