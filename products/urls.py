from django.urls import path

from products.views.create import (BrandCreateView, CategoryCreateView,
                                   ProductCreateView, ProductImageCreateView,
                                   ProductSpecificationCreateView)
from products.views.delete import (BrandDeleteView, CategoryDeleteView,
                                   ProductDeleteView, ProductImageDeleteView,
                                   ProductSpecificationDeleteView)
from products.views.edit import (BrandUpdateView, CategoryUpdateView,
                                 ProductImageUpdateView,
                                 ProductSalesDecreaseView,
                                 ProductSalesIncreaseView,
                                 ProductSpecificationUpdateView,
                                 ProductUpdateView)
from products.views.get import (BrandAllListView, BrandDetailView,
                                CategoryAllListView, CategoryDetailView,
                                FilterProductListView,
                                MostProductBrandListView,
                                MostProductCategoryListView,
                                ProductAllListView, ProductDetailView,
                                ProductDiscountedListView,
                                ProductHiddenListView, ProductImageListView,
                                ProductMostSellingListView,
                                ProductShownListView, ProductSimilarListView,
                                ProductSpecificationListView)
from products.views.hide import ProductHideView
from products.views.show import ProductShowView

urlpatterns = [
    path("product/", ProductShownListView.as_view(), name="products-list"),
    path("product/all/", ProductAllListView.as_view(), name="products-all-list"),
    path(
        "product/hidden/", ProductHiddenListView.as_view(), name="products-hidden-list"
    ),
    path("product/create/", ProductCreateView.as_view(), name="products-create"),
    path(
        "product/update/<int:product_id>/",
        ProductUpdateView.as_view(),
        name="products-update",
    ),
    path(
        "product/delete/<int:product_id>/",
        ProductDeleteView.as_view(),
        name="products-delete",
    ),
    path(
        "product/hide/<int:product_id>/",
        ProductHideView.as_view(),
        name="products-hide",
    ),
    path(
        "product/show/<int:product_id>/",
        ProductShowView.as_view(),
        name="products-show",
    ),
    path("product/filter/", FilterProductListView.as_view(), name="products-filter"),
    path(
        "product/increase/<int:product_id>/",
        ProductSalesIncreaseView.as_view(),
        name="products-increase",
    ),
    path(
        "product/decrease/<int:product_id>/",
        ProductSalesDecreaseView.as_view(),
        name="products-decrease",
    ),
    path(
        "product/most-selling/",
        ProductMostSellingListView.as_view(),
        name="products-most-selling-list",
    ),
    path(
        "product/discounted/",
        ProductDiscountedListView.as_view(),
        name="products-discounted-list",
    ),
    path("category/", CategoryAllListView.as_view(), name="category-list"),
    path("category/create/", CategoryCreateView.as_view(), name="category-create"),
    path(
        "category/update/<int:category_id>/",
        CategoryUpdateView.as_view(),
        name="category-update",
    ),
    path(
        "category/delete/<int:category_id>/",
        CategoryDeleteView.as_view(),
        name="category-delete",
    ),
    path(
        "category/most-product/",
        MostProductCategoryListView.as_view(),
        name="products-most-selling-list",
    ),
    path("brand/", BrandAllListView.as_view(), name="brand-list"),
    path("brand/create/", BrandCreateView.as_view(), name="brand-create"),
    path(
        "brand/update/<int:brand_id>/", BrandUpdateView.as_view(), name="brand-update"
    ),
    path(
        "brand/delete/<int:brand_id>/", BrandDeleteView.as_view(), name="brand-delete"
    ),
    path(
        "brand/most-product/",
        MostProductBrandListView.as_view(),
        name="products-most-selling-list",
    ),
    path(
        "product/specifications/create/<int:product_id>/",
        ProductSpecificationCreateView.as_view(),
        name="specification-create",
    ),
    path(
        "product/specifications/update/<int:product_specification_id>/",
        ProductSpecificationUpdateView.as_view(),
        name="specification-update",
    ),
    path(
        "product/specifications/delete/<int:product_specification_id>/",
        ProductSpecificationDeleteView.as_view(),
        name="specification-delete",
    ),
    path(
        "product/image/create/<int:product_id>/",
        ProductImageCreateView.as_view(),
        name="productimage-create",
    ),
    path(
        "product/image/update/<int:product_image_id>/",
        ProductImageUpdateView.as_view(),
        name="productimage-update",
    ),
    path(
        "product/image/delete/<int:product_image_id>/",
        ProductImageDeleteView.as_view(),
        name="product-image-delete",
    ),
    path(
        "product/<slug:product_slug>/",
        ProductDetailView.as_view(),
        name="products-detail",
    ),
    path(
        "category/<int:category_id>/",
        CategoryDetailView.as_view(),
        name="category-detail",
    ),
    path("brand/<int:brand_id>/", BrandDetailView.as_view(), name="brand-detail"),
    path(
        "product/image/<slug:product_slug>/",
        ProductImageListView.as_view(),
        name="product-image-list",
    ),
    path(
        "product/specifications/<slug:product_slug>/",
        ProductSpecificationListView.as_view(),
        name="specification-list",
    ),
    path(
        "product/similar/<slug:product_slug>/",
        ProductSimilarListView.as_view(),
        name="trainings-similar-list-by-level",
    ),
]
