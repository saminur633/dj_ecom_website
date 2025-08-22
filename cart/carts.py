from django.conf import settings
from product.models import Product
from .models import Coupon

class Cart:
    def __init__(self, request):
        self.session = request.session
        self.cart_id = settings.CART_ID
        self.coupon_id = settings.COUPON_ID
        cart = self.session.get(self.cart_id)
        coupon = self.session.get(self.coupon_id)
        if not cart:
            cart = self.session[self.cart_id] = {}
        self.cart = cart
        self.coupon = self.session.get(self.coupon_id)

    def update(self, product_id, quantity=1):
        product = Product.objects.get(id=product_id)
        product_id_str = str(product_id)

        if product_id_str not in self.cart:
            self.cart[product_id_str] = {
                'quantity': 0,
                'subtotal': 0.0,
            }

        self.cart[product_id_str]['quantity'] += quantity
        self.cart[product_id_str]['subtotal'] = self.cart[product_id_str]['quantity'] * float(product.price)

        # Remove item if quantity less than 1
        if self.cart[product_id_str]['quantity'] < 1:
            del self.cart[product_id_str]

        self.save()
    def add_coupons(self , coupon_id):
        self.session[self.coupon_id] = coupon_id
        self.save()

    def __iter__(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        cart = self.cart.copy()

        for product in products:
            item = cart[str(product.id)]
            item['product'] = product  # ✅ now this is a real object, not a dict
            item['subtotal'] = item['quantity'] * float(product.price)
            yield item

    def save(self):
        self.session[self.cart_id] = self.cart
        self.session.modified = True

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())
    
    def clear(self):
        self.cart = {}  # clear the cart dict in memory
        self.session[self.cart_id] = self.cart  # overwrite session with empty dict
        self.session.modified = True
    def total(self):
        amount = sum(product['subtotal'] for product in self.cart.values())
        if self.coupon:
            coupon = Coupon.objects.get(id= self.coupon)
            amount -= amount * (coupon.discount/100)
        return amount