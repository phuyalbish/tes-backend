from django.urls import path

from students.views.create import StudentCreateRegisterView, StudentCreateView, StudentRegisterView
from students.views.delete import StudentDeleteView
from students.views.edit import StudentUpdateView
from students.views.get import (StudentAllListView, StudentDetailView,
                                StudentHiddenListView,
                                StudentNotVerifiedListView,
                                StudentShownListView, StudentVerifiedListView)
from students.views.hide import StudentHideView, StudentRemoveVerificationView
from students.views.show import StudentShowView, StudentVerificationView

urlpatterns = [
    path("student/", StudentShownListView.as_view(), name="students-list"),
    path("student/all/", StudentAllListView.as_view(), name="students-all-list"),
    path(
        "student/hidden/", StudentHiddenListView.as_view(), name="students-hidden-list"
    ),
    path(
        "student/not/verified/",
        StudentNotVerifiedListView.as_view(),
        name="students-not-verified-list",
    ),
    path(
        "student/verified/",
        StudentVerifiedListView.as_view(),
        name="students-verified-list",
    ),
    path(
        "student/<int:student_id>/", StudentDetailView.as_view(), name="students-detail"
    ),
    path("student/create/", StudentCreateView.as_view(), name="students-create"),
    path(
        "student/create/register/",
        StudentCreateRegisterView.as_view(),
        name="students-create-register",
    ),
    path(
        "student/register/",
        StudentRegisterView.as_view(),
        name="students-register",
    ),
    path(
        "student/update/<int:student_id>/",
        StudentUpdateView.as_view(),
        name="students-update",
    ),
    path(
        "student/delete/<int:student_id>/",
        StudentDeleteView.as_view(),
        name="students-delete",
    ),
    path(
        "student/hide/<int:student_id>/",
        StudentHideView.as_view(),
        name="students-hide",
    ),
    path(
        "student/show/<int:student_id>/",
        StudentShowView.as_view(),
        name="students-show",
    ),
    path(
        "student/verify/<int:student_id>/",
        StudentVerificationView.as_view(),
        name="students-verify",
    ),
    path(
        "student/remove/verification/<int:student_id>/",
        StudentRemoveVerificationView.as_view(),
        name="students-remove-verification",
    ),
]
