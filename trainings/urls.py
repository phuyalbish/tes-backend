from django.urls import path

from trainings.views.create import (TrainingCreateView, TrainingFAQCreateView,
                                    TrainingImageCreateView,
                                    TrainingSyllabusCreateView)
from trainings.views.delete import (TrainingDeleteView, TrainingFAQDeleteView,
                                    TrainingImageDeleteView,
                                    TrainingSyllabusDeleteView)
from trainings.views.edit import (TrainingFAQUpdateView,
                                  TrainingImageUpdateView,
                                  TrainingSyllabusUpdateView,
                                  TrainingUpdateView)
from trainings.views.get import (SearchListView, TrainingAllListView,
                                 TrainingDetailView, TrainingFAQListView,
                                 TrainingFilterLevelView,
                                 TrainingHiddenListView, TrainingIDView,
                                 TrainingImageListView, TrainingLevelView,
                                 TrainingShownListView,
                                 TrainingSimilarLevelListView,
                                 TrainingSyllabusListView,
                                 UpcomingTrainingView)
from trainings.views.hide import TrainingHideView
from trainings.views.show import TrainingShowView

urlpatterns = [
    path("training/levels/", TrainingLevelView.as_view(), name="training-level"),
    path(
        "training/filter/level/",
        TrainingFilterLevelView.as_view(),
        name="training-filter-by-view",
    ),
    path("search/<str:search_name>/", SearchListView.as_view(), name="trainings-list"),
    path("training/", TrainingShownListView.as_view(), name="trainings-list"),
    path(
        "training/upcoming/", UpcomingTrainingView.as_view(), name="upcoming-trainings"
    ),
    path("training/all/", TrainingAllListView.as_view(), name="trainings-all-list"),
    path(
        "training/hidden/",
        TrainingHiddenListView.as_view(),
        name="trainings-hidden-list",
    ),
    path("training/create/", TrainingCreateView.as_view(), name="trainings-create-1"),
    path(
        "training/update/<int:training_id>/",
        TrainingUpdateView.as_view(),
        name="trainings-update",
    ),
    path(
        "training/delete/<int:training_id>/",
        TrainingDeleteView.as_view(),
        name="trainings-delete",
    ),
    path(
        "training/hide/<int:training_id>/",
        TrainingHideView.as_view(),
        name="trainings-hide",
    ),
    path(
        "training/show/<int:training_id>/",
        TrainingShowView.as_view(),
        name="trainings-show",
    ),
    path(
        "training/image/create/<int:training_id>/",
        TrainingImageCreateView.as_view(),
        name="training-image-create",
    ),
    path(
        "training/image/update/<int:training_image_id>/",
        TrainingImageUpdateView.as_view(),
        name="training-image-update",
    ),
    path(
        "training/image/delete/<int:training_image_id>/",
        TrainingImageDeleteView.as_view(),
        name="training-image-delete",
    ),
    path(
        "training/faq/create/<int:training_id>/",
        TrainingFAQCreateView.as_view(),
        name="training-faq-create",
    ),
    path(
        "training/faq/update/<int:training_faq_id>/",
        TrainingFAQUpdateView.as_view(),
        name="training-faq-update",
    ),
    path(
        "training/faq/delete/<int:training_faq_id>/",
        TrainingFAQDeleteView.as_view(),
        name="training-faq-delete",
    ),
    path(
        "training/syllabus/create/<int:training_id>/",
        TrainingSyllabusCreateView.as_view(),
        name="trainingsyllabus-create",
    ),
    path(
        "training/syllabus/update/<int:syllabus_id>/",
        TrainingSyllabusUpdateView.as_view(),
        name="training-syllabus-update",
    ),
    path(
        "training/syllabus/delete/<int:syllabus_id>/",
        TrainingSyllabusDeleteView.as_view(),
        name="training-syllabus-delete",
    ),
    path(
        "training/<slug:training_slug>/",
        TrainingDetailView.as_view(),
        name="trainings-detail",
    ),
    path(
        "training/id/<slug:training_slug>/",
        TrainingIDView.as_view(),
        name="trainings-detail",
    ),
    path(
        "training/<slug:training_slug>/",
        TrainingDetailView.as_view(),
        name="trainings-detail",
    ),
    path(
        "training/id/<slug:training_slug>/",
        TrainingIDView.as_view(),
        name="trainings-detail",
    ),
    path(
        "training/image/<slug:training_slug>/",
        TrainingImageListView.as_view(),
        name="training-image-list",
    ),
    path(
        "training/faq/<slug:training_slug>/",
        TrainingFAQListView.as_view(),
        name="training-faq-list",
    ),
    path(
        "training/syllabus/<slug:training_slug>/",
        TrainingSyllabusListView.as_view(),
        name="training-syllabus-list",
    ),
    path(
        "training/similar/<slug:training_slug>/",
        TrainingSimilarLevelListView.as_view(),
        name="trainings-similar-list-by-level",
    ),
    # The issue here due to URL pattern matching order in Django. Django evaluates URL patterns from top to bottom,
    # and the first pattern that matches the incoming request is executed.
    # If a more generic pattern (e.g., path("training/<slug:training_slug>/")) appears before a more specific one
    # (e.g., path('training/filter_by_level/')), the generic pattern will match first,
    # preventing the specific one from being accessed.
    path(
        "training/<slug:training_slug>/",
        TrainingDetailView.as_view(),
        name="trainings-detail",
    ),
    path(
        "training/id/<slug:training_slug>/",
        TrainingIDView.as_view(),
        name="trainings-detail",
    ),
]
