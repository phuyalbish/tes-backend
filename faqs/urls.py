from django.urls import path

from faqs.views.create import FAQCreateView
from faqs.views.delete import FAQDeleteView
from faqs.views.edit import FAQUpdateView
from faqs.views.get import FAQAllListView

urlpatterns = [
    path("faqs/", FAQCreateView.as_view(), name="create-faq"),
    path("faqs/all/", FAQAllListView.as_view(), name="get-all-faq"),
    path("faqs/delete/<int:faq_id>/", FAQDeleteView.as_view(), name="delete-faq"),
    path("faqs/update/<int:faq_id>/", FAQUpdateView.as_view(), name="update-faq"),
]
