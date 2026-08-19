from django.urls import path

from .views import products, boxes


urlpatterns = [
    path("products/", products, name="products"),
    path("boxes/", boxes, name="boxes"),
]