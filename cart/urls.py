from django.urls import path
from .views import AddToCart, CartItem, AddCoupon

urlpatterns = [
    path('add-to-cart/<int:product_id>/', AddToCart.as_view(), name='add-to-cart'),
    path('cart/', CartItem.as_view(), name='cart'),
    path('add-coupon/', AddCoupon.as_view(), name='add-coupon'),
]
