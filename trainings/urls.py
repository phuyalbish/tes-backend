from django.urls import path
from trainings.views.create import TrainingCreateView, TrainingImageCreateView
from trainings.views.edit import TrainingUpdateView, TrainingImageUpdateView
from trainings.views.get import TrainingAllListView, TrainingDetailView, TrainingHiddenListView, TrainingShownListView, TrainingImageListView, TrainingSimilarLevelListView
from trainings.views.delete import TrainingDeleteView, TrainingImageDeleteView
from trainings.views.hide import TrainingHideView
from trainings.views.show import TrainingShowView
urlpatterns = [
    path("training/", TrainingShownListView.as_view(), name='trainings-list'),
    path("training/all/", TrainingAllListView.as_view(), name='trainings-all-list'),
    path("training/hidden/", TrainingHiddenListView.as_view(), name='trainings-hidden-list'),

    path("training/similar/<str:level_name>/<int:training_id>", TrainingSimilarLevelListView.as_view(), name='trainings-similar-list-by-level'),


    path("training/create/", TrainingCreateView.as_view(), name='trainings-create-1'),

    path("training/update/<int:training_id>/", TrainingUpdateView.as_view(), name='trainings-update'),
    path("training/delete/<int:training_id>/", TrainingDeleteView.as_view(), name='trainings-delete'),
    path("training/hide/<int:training_id>/", TrainingHideView.as_view(), name='trainings-hide'),
    path("training/show/<int:training_id>/", TrainingShowView.as_view(), name='trainings-show'),



    path("training/image/<int:training_id>/", TrainingImageListView.as_view(), name='training-image-list'),
    path("training/image/create/<int:training_id>/", TrainingImageCreateView.as_view(), name='trainingimage-create'),
    path("training/image/update/<int:training_image_id>/", TrainingImageUpdateView.as_view(), name='training-image-update'),
    path("training/image/delete/<int:training_image_id>/", TrainingImageDeleteView.as_view(), name='training-image-delete'),


    path("training/<slug:training_slug>/", TrainingDetailView.as_view(), name='trainings-detail'),
]