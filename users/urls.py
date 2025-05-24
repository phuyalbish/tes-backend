from django.urls import path

from users.views.create import AdminCreateView, StaffCreateView
from users.views.credential import CredentialView
from users.views.delete import AdminDeleteView, StaffDeleteView
from users.views.edit import (AdminUpdateView, ProfileUpdateView,
                              StaffUpdateView)
from users.views.get import (AdminDeletedListView, AdminDetailView,
                             AdminListView, StaffDeletedListView,
                             StaffDetailView, StaffListView, UserDetailView)
from users.views.hide import AdminHideView, StaffHideView
from users.views.login import LoginView
from users.views.recover import AdminRecoverView, StaffRecoverView
from users.views.remove_cover import CoverImageRemoveView
from users.views.remove_profile import ProfileImageRemoveView
from users.views.show import AdminShowView, StaffShowView

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("credential/", CredentialView.as_view(), name="credential"),
    path("user/", UserDetailView.as_view(), name="get_login_user_detail"),
    path("admin/<int:user_id>/", AdminDetailView.as_view(), name="get_admin_specific"),
    path("admin/", AdminListView.as_view(), name="get_admin"),
    path("staff/<int:user_id>/", StaffDetailView.as_view(), name="get_staff_specific"),
    path("staff/", StaffListView.as_view(), name="get_staff"),
    path("admin/deleted/", AdminDeletedListView.as_view(), name="get_deleted_admin"),
    path("staff/deleted/", StaffDeletedListView.as_view(), name="get_deleted_staff"),
    path("staff/create/", StaffCreateView.as_view(), name="create_staff"),
    path("admin/create/", AdminCreateView.as_view(), name="create_admin"),
    path("profile/update/", ProfileUpdateView.as_view(), name="edit_self"),
    path("admin/update/<int:user_id>/", AdminUpdateView.as_view(), name="edit_admin"),
    path("staff/update/<int:user_id>/", StaffUpdateView.as_view(), name="edit_staff"),
    path("admin/delete/<int:user_id>/", AdminDeleteView.as_view(), name="delete_admin"),
    path("staff/delete/<int:user_id>/", StaffDeleteView.as_view(), name="delete_staff"),
    path("staff/show/<int:user_id>/", StaffShowView.as_view(), name="show_staff"),
    path("staff/hide/<int:user_id>/", StaffHideView.as_view(), name="hide_staff"),
    path("admin/show/<int:user_id>/", AdminShowView.as_view(), name="show_admin"),
    path("admin/hide/<int:user_id>/", AdminHideView.as_view(), name="hide_admin"),
    path(
        "admin/recover/<int:user_id>/", AdminRecoverView.as_view(), name="recover_admin"
    ),
    path(
        "staff/recover/<int:user_id>/", StaffRecoverView.as_view(), name="recover_staff"
    ),
    path(
        "admin/delete/profile/<int:pk>/",
        ProfileImageRemoveView.as_view(),
        name="profile-image-delete",
    ),
    path(
        "admin/delete/cover/<int:pk>/",
        CoverImageRemoveView.as_view(),
        name="cover-image-delete",
    ),
]
