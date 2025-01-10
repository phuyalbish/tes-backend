from django.urls import path
from offers.views.create import OfferCreateView, OfferDisplayCreateUpdateView
from offers.views.edit import OfferUpdateView
from offers.views.get import OfferAllListView, OfferDetailView, OfferHomeListView, OfferTrainingListView, OfferProductListView, OfferDisplayDetailView, OfferDisplayHomeDetailView, OfferDisplayProductDetailView, OfferDisplayTrainingDetailView
from offers.views.delete import OfferDeleteView
from offers.views.hide import OfferHomeView, OfferTrainingView,  OfferProductView
urlpatterns = [
    path("offer/", OfferAllListView.as_view(), name='offers-list'),
    path("offer/home/", OfferHomeListView.as_view(), name='offers-home-list'),
    path("offer/training/", OfferTrainingListView.as_view(), name='offers-home-list'),
    path("offer/product/", OfferProductListView.as_view(), name='offers-home-list'),
    path("offer/<int:offer_id>/", OfferDetailView.as_view(), name='offers-detail'),
    path("offer/create/", OfferCreateView.as_view(), name='offers-create'),
    path("offer/update/<int:offer_id>/", OfferUpdateView.as_view(), name='offers-update'),
    path("offer/delete/<int:offer_id>/", OfferDeleteView.as_view(), name='offers-delete'),
    path("offer/home/<int:offer_id>/", OfferHomeView.as_view(), name='offers-home'),
    path("offer/training/<int:offer_id>/", OfferTrainingView.as_view(), name='offers-training'),
    path("offer/product/<int:offer_id>/", OfferProductView.as_view(), name='offers-product'),


    path('offer/display/create_update/', OfferDisplayCreateUpdateView.as_view(), name="create_or_update_offer_display"),
    path('offer/display/', OfferDisplayDetailView.as_view(), name='get_offer_display_detail'),
    path('offer/display/home/', OfferDisplayHomeDetailView.as_view(), name='get_offer_display_home_detail'),
    path('offer/display/product/', OfferDisplayProductDetailView.as_view(), name='get_offer_display_product_detail'),
    path('offer/display/training/', OfferDisplayTrainingDetailView.as_view(), name='get_offer_display_training_detail'),


]