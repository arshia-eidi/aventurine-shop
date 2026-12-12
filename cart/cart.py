from products.models import Product

CART_SESSION_ID = 'cart'


class Cart:
    def __init__(self, request):
        self.session = request.session
        self.cart = self.session.get(CART_SESSION_ID, {})

    def __iter__(self):
        products = Product.objects.in_bulk(self.cart)
        for product_id, item in self.cart.items():
            product = products.get(int(product_id))
            if product and item['quantity'] > 0:
                yield {
                    'product': product,
                    'quantity': item['quantity'],
                    'price': product.price,
                    'total_price': product.price * item['quantity'],
                }

    def remove(self, product):
        if self.cart.pop(str(product.pk), None) is not None:
            self.save()

    def remove_one(self, product, quantity=1):
        if quantity < 1:
            return
        item = self.cart.get(str(product.pk))
        if item is None:
            return
        if item['quantity'] <= quantity:
            self.remove(product)
        else:
            item['quantity'] -= quantity
            self.save()

    def add(self, product, quantity=1):
        if not product.available or product.quantity < 1 or quantity < 1:
            return
        item = self.cart.setdefault(str(product.pk), {'quantity': 0})
        item['quantity'] = min(product.quantity, item['quantity'] + quantity)
        self.save()

    def save(self):
        self.session[CART_SESSION_ID] = self.cart

    def get_total_price(self):
        return sum(item['total_price'] for item in self)

    def get_total_quantity(self):
        return sum(item['quantity'] for item in self)

    def clear(self):
        self.session.pop(CART_SESSION_ID, None)
        self.cart = {}
