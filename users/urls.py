from django.urls import path
from users.views.login import LoginView
from users.views.credential import CredentialView
from users.views.create import StaffCreateView, AdminCreateView
from users.views.edit import ProfileUpdateView, StaffUpdateView, AdminUpdateView
from users.views.delete import AdminDeleteView, StaffDeleteView
from users.views.recover import AdminRecoverView, StaffRecoverView
from users.views.get import AdminListView, AdminDeletedListView, AdminDetailView
from users.views.get import StaffListView,StaffDeletedListView,  StaffDetailView, UserDetailView
from users.views.show import StaffShowView, AdminShowView
from users.views.hide import StaffHideView, AdminHideView
from users.views.remove_profile import ProfileImageRemoveView
from users.views.remove_cover import CoverImageRemoveView

urlpatterns = [
    path('login/', LoginView.as_view(),name='login'),
    path('credential/', CredentialView.as_view(),name='credential'),
    path('user/', UserDetailView.as_view(), name='get_login_user_detail'),
    path('admin/<int:user_id>/', AdminDetailView.as_view(), name="get_admin_specific"),
    path('admin/', AdminListView.as_view(), name="get_admin"),
    path('staff/<int:user_id>/', StaffDetailView.as_view(), name="get_staff_specific"),
    path('staff/', StaffListView.as_view(), name="get_staff"),
    path('admin/deleted/', AdminDeletedListView.as_view(), name="get_deleted_admin"),
    path('staff/deleted/', StaffDeletedListView.as_view(), name="get_deleted_staff"),



    path('staff/create/', StaffCreateView.as_view(), name="create_staff"),
    path('admin/create/', AdminCreateView.as_view(), name="create_admin"),


    path('profile/update/', ProfileUpdateView.as_view(), name="edit_self"),

    path('admin/update/<int:user_id>/', AdminUpdateView.as_view(), name="edit_admin"),
    path('staff/update/<int:user_id>/', StaffUpdateView.as_view(), name="edit_staff"),
    path('admin/delete/<int:user_id>/', AdminDeleteView.as_view(), name="delete_admin"),
    path('staff/delete/<int:user_id>/', StaffDeleteView.as_view(), name="delete_staff"),
    path('staff/disable/<int:user_id>/', StaffShowView.as_view(), name="disable_staff"),
    path('staff/enable/<int:user_id>/', StaffHideView.as_view(), name="enable_staff"),

    path('admin/disable/<int:user_id>/', AdminShowView.as_view(), name="disable_admin"),
    path('admin/enable/<int:user_id>/', AdminHideView.as_view(), name="enable_admin"),
    path('admin/recover/<int:user_id>/', AdminRecoverView.as_view(), name="recover_admin"),
    path('staff/recover/<int:user_id>/', StaffRecoverView.as_view(), name="recover_staff"),
    path('admin/delete/profile/<int:pk>/', ProfileImageRemoveView.as_view(), name='profile-image-delete'),
    path('admin/delete/cover/<int:pk>/', CoverImageRemoveView.as_view(), name='cover-image-delete'),


]