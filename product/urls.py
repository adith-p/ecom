from django.urls import path
from . import views

urlpatterns = [
    path(
        "products/",
        views.GetAllProducts.as_view(),
        name="product-list",
    ),
    path(
        "products/<product_id>/",
        views.ProductApiView.as_view(),
        name="product-details",
    ),
    path(
        "category/",
        views.GetAllCategoryApiView.as_view(),
        name="category-list",
    ),
    path(
        "category/<category_id>/",
        views.CategoryApiView.as_view(),
        name="category-details",
    ),
]
