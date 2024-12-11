from django.urls import path
from products.views.create import ProductCreateView, CategoryCreateView
from products.views.edit import ProductUpdateView, CategoryUpdateView
from products.views.get import ProductAllListView, ProductDetailView, ProductHiddenListView, ProductShownListView, CategoryDetailView, CategoryAllListView
from products.views.delete import ProductDeleteView, CategoryDeleteView
from products.views.hide import ProductHideView
from products.views.show import ProductShowView
urlpatterns = [
    path("products/", ProductShownListView.as_view(), name='products-list'),
    path("products/all/", ProductAllListView.as_view(), name='products-all-list'),
    path("products/hidden/", ProductHiddenListView.as_view(), name='products-hidden-list'),
    path("products/<int:product_id>/", ProductDetailView.as_view(), name='products-detail'),
    path("products/create/", ProductCreateView.as_view(), name='products-create'),
    path("products/update/<int:product_id>/", ProductUpdateView.as_view(), name='products-update'),
    path("products/delete/<int:product_id>/", ProductDeleteView.as_view(), name='products-delete'),
    path("products/hide/<int:product_id>/", ProductHideView.as_view(), name='products-hide'),
    path("products/show/<int:product_id>/", ProductShowView.as_view(), name='products-show'),


    path("categories/", CategoryAllListView.as_view(), name='category-list'),
    path("categories/<int:category_id>/", CategoryDetailView.as_view(), name='categor-detail'),
    path("categories/create/", CategoryCreateView.as_view(), name='category-create'),
    path("categories/update/<int:category_id>/", CategoryUpdateView.as_view(), name='category-update'),
    path("categories/delete/<int:category_id>/", CategoryDeleteView.as_view(), name='category-delete'),
]
