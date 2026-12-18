from django.urls import path

from sizemate import views

urlpatterns = [
    path("", views.home, name="home"),
    path("api/v1/source", views.source_notice, name="source_notice"),
    path("api/v1/brands", views.list_brands, name="list_brands"),
    path("api/v1/brands/<int:brand_id>/charts", views.brand_charts, name="brand_charts"),
    path("api/v1/brands/<int:brand_id>/sizes", views.brand_sizes, name="brand_sizes"),
    path(
        "api/v1/brands/<int:brand_id>/measurement-guide",
        views.measurement_guide,
        name="measurement_guide",
    ),
    path("api/v1/recommend", views.recommend, name="recommend"),
    path("api/v1/convert", views.convert_size, name="convert_size"),
    path("api/v1/ocr/measurements", views.read_measurement_image, name="read_measurement_image"),
]