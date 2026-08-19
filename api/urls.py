from django.urls import path

from .views import products, boxes, orders, recommend_order_box


urlpatterns = [
    path("products/", products, name="products"),
    path("boxes/", boxes, name="boxes"),
    path("orders/", orders, name="orders"),
    path(
        "orders/<int:order_id>/recommend-box/",
        recommend_order_box,
        name="recommend-order-box",
    ),
]