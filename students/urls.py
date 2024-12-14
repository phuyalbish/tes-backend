from django.urls import path
from students.views.create import StudentCreateView
from students.views.edit import StudentUpdateView
from students.views.get import StudentAllListView, StudentDetailView, StudentHiddenListView, StudentShownListView
from students.views.delete import StudentDeleteView
from students.views.hide import StudentHideView
from students.views.show import StudentShowView
urlpatterns = [
    path("student/", StudentShownListView.as_view(), name='students-list'),
    path("student/all/", StudentAllListView.as_view(), name='students-all-list'),
    path("student/hidden/", StudentHiddenListView.as_view(), name='students-hidden-list'),
    path("student/<int:student_id>/", StudentDetailView.as_view(), name='students-detail'),
    path("student/create/", StudentCreateView.as_view(), name='students-create'),
    path("student/update/<int:student_id>/", StudentUpdateView.as_view(), name='students-update'),
    path("student/delete/<int:student_id>/", StudentDeleteView.as_view(), name='students-delete'),
    path("student/hide/<int:student_id>/", StudentHideView.as_view(), name='students-hide'),
    path("student/show/<int:student_id>/", StudentShowView.as_view(), name='students-show')

]