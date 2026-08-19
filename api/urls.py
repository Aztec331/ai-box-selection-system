from django.urls import path

from .views import products, boxes, orders


urlpatterns = [
    path("products/", products, name="products"),
    path("boxes/", boxes, name="boxes"),
    path("orders/", orders, name="orders"),
]