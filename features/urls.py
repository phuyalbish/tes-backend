from django.urls import path
from features.views.create import CreateFeatureView, CreateSlideImageView
from features.views.get import ListAllFeatureView, ListAllSlideImageView
from features.views.edit import UpdateFeatureView
from features.views.delete import DeleteFeatureView, DeleteSlideImageView

urlpatterns = [
    path('features/', CreateFeatureView.as_view(), name="create-feature"),
    path('features/all/', ListAllFeatureView.as_view(), name="get-all-feature"),
    path('features/delete/<int:feature_id>/', DeleteFeatureView.as_view(), name="delete-feature"),
    path('features/update/<int:feature_id>/', UpdateFeatureView.as_view(), name="update-feature"),


    path('slide/image/', CreateSlideImageView.as_view(), name="create-slideimage"),
    path('slide/image/all/', ListAllSlideImageView.as_view(), name="get-all-slideimage"),
    path('slide/image/delete/<int:slideimage_id>/', DeleteSlideImageView.as_view(), name="delete-slideimage"),
]