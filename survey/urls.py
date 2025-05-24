from django.urls import path

from . import views

urlpatterns = [
    path("survey/", views.SurveyListView.as_view()),
    path("survey/create/", views.SurveyCreateView.as_view()),
    path("survey/increase/<int:survey_id>/", views.SurveyIncreaseView.as_view()),
    path("survey/update/<int:survey_id>/", views.SurveyUpdateView.as_view()),
    path("survey/delete/<int:survey_id>/", views.SurveyDeleteView.as_view()),
    path("survey/deleted/", views.SurveyDeletedListView.as_view()),
    path("survey/recover/<int:survey_id>/", views.SurveyRecoverView.as_view()),
]
