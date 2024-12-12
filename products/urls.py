from django.urls import path
from products.views.create import ProductCreateView, CategoryCreateView
from products.views.edit import ProductUpdateView, CategoryUpdateView
from products.views.get import ProductAllListView, ProductDetailView, ProductHiddenListView, ProductShownListView, CategoryDetailView, CategoryAllListView
from products.views.delete import ProductDeleteView, CategoryDeleteView
from products.views.hide import ProductHideView
from products.views.show import ProductShowView
urlpatterns = [
    path("product/", ProductShownListView.as_view(), name='products-list'),
    path("product/all/", ProductAllListView.as_view(), name='products-all-list'),
    path("product/hidden/", ProductHiddenListView.as_view(), name='products-hidden-list'),
    path("product/<int:product_id>/", ProductDetailView.as_view(), name='products-detail'),
    path("product/create/", ProductCreateView.as_view(), name='products-create'),
    path("product/update/<int:product_id>/", ProductUpdateView.as_view(), name='products-update'),
    path("product/delete/<int:product_id>/", ProductDeleteView.as_view(), name='products-delete'),
    path("product/hide/<int:product_id>/", ProductHideView.as_view(), name='products-hide'),
    path("product/show/<int:product_id>/", ProductShowView.as_view(), name='products-show'),


    path("category/", CategoryAllListView.as_view(), name='category-list'),
    path("category/<int:category_id>/", CategoryDetailView.as_view(), name='categor-detail'),
    path("category/create/", CategoryCreateView.as_view(), name='category-create'),
    path("category/update/<int:category_id>/", CategoryUpdateView.as_view(), name='category-update'),
    path("category/delete/<int:category_id>/", CategoryDeleteView.as_view(), name='category-delete'),
]
