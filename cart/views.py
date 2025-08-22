from django.shortcuts import get_object_or_404, redirect
from django.views import generic
from django.contrib import messages
from django.utils import timezone
from .carts import Cart
from product.models import Product
from .models import Coupon
from datetime import datetime


class AddToCart(generic.View):
    def post(self, request, *args, **kwargs):
        product = get_object_or_404(Product, id=kwargs.get('product_id'))
        cart = Cart(request)
        cart.update(product.id, 1)
        messages.success(request, f"{product.title} added to cart.")
        return redirect("cart")


class CartItem(generic.TemplateView):
    template_name = 'Cart/cart.html'

    def get(self, request, *args, **kwargs):
        cart = Cart(request)

        product_id = request.GET.get('product_id')
        quantity = request.GET.get('quantity')
        clear = request.GET.get('clear')

        # ✅ Clear cart
        if clear and clear.lower() == "true":
            cart.clear()
            messages.info(request, "Cart cleared successfully.")
            return redirect('cart')

        # ✅ Update cart if product exists and is in stock
        if product_id and quantity:
            try:
                product_id = int(product_id)
                quantity = int(quantity)
            except ValueError:
                messages.error(request, "Invalid product or quantity.")
            else:
                product = get_object_or_404(Product, id=product_id)

                if product.in_stock:  # Boolean check
                    cart.update(product_id, quantity)
                    messages.success(request, f"{product.title} quantity updated.")
                else:
                    messages.warning(request, f"{product.title} is out of stock.")
            return redirect('cart')

        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cart'] = Cart(self.request)
        return context
    
class AddCoupon(generic.View):
    def post(self, request, *args, **kwargs):
        code = request.POST.get("coupon", "").strip()
        coupon_qs = Coupon.objects.filter(code__iexact=code, active=True)
        cart = Cart(request)

        if coupon_qs.exists():
            coupon = coupon_qs.first()
            current_date = timezone.now().date()

            if current_date > coupon.expiry_date:
                messages.warning(request, "The coupon has expired.")
                return redirect("cart")

            if current_date < coupon.active_date:
                messages.warning(request, "The coupon is not yet active.")
                return redirect("cart")
            if cart.total() < coupon.required_amount_to_use_coupon:
                messages.warning(request, f"you have to shop at least{coupon.required_amount_to_use_coupon} to use  this coupon code")
                return redirect("cart")

            cart.add_coupons(coupon.id)  # session এ coupon save হবে
            messages.success(request, "Your coupon has been successfully applied.")
            return redirect("cart")

        else:
            messages.warning(request, "This coupon is not active or has expired.")
            return redirect("cart")