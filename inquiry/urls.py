from django.urls import path

from inquiry.views.create import CreateInquiryView
from inquiry.views.delete import DeleteInquiryView
from inquiry.views.get import ListAllInquiryView

urlpatterns = [
    path("inquiry/all/", ListAllInquiryView.as_view(), name="list-inquiries"),
    path("inquiry/create/", CreateInquiryView.as_view(), name="create-inquiry"),
    path(
        "inquiry/delete/<int:inquiry_id>/",
        DeleteInquiryView.as_view(),
        name="delete-inquiry",
    ),
]
