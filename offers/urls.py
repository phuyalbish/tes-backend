from django.urls import path
from offers.views.create import OfferCreateView
from offers.views.edit import OfferUpdateView
from offers.views.get import OfferAllListView, OfferDetailView, OfferHiddenListView, OfferShownListView
from offers.views.delete import OfferDeleteView
from offers.views.hide import OfferHideView
from offers.views.show import OfferShowView
urlpatterns = [
    path("offer/", OfferShownListView.as_view(), name='offers-list'),
    path("offer/all/", OfferAllListView.as_view(), name='offers-all-list'),
    path("offer/hidden/", OfferHiddenListView.as_view(), name='offers-hidden-list'),
    path("offer/<int:offer_id>/", OfferDetailView.as_view(), name='offers-detail'),
    path("offer/create/", OfferCreateView.as_view(), name='offers-create'),
    path("offer/update/<int:offer_id>/", OfferUpdateView.as_view(), name='offers-update'),
    path("offer/delete/<int:offer_id>/", OfferDeleteView.as_view(), name='offers-delete'),
    path("offer/hide/<int:offer_id>/", OfferHideView.as_view(), name='offers-hide'),
    path("offer/show/<int:offer_id>/", OfferShowView.as_view(), name='offers-show')

]