from django.db import models
from django.conf import settings
from accounts.models import User, UserAddress
from products.models import Product


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', verbose_name='کاربر')
    created = models.DateTimeField(auto_now_add=True)
    address = models.ForeignKey(UserAddress, on_delete=models.CASCADE, related_name='order_address', verbose_name='آدرس')
    paid = models.BooleanField(default=False, verbose_name='وضعیت پرداخت')
    discount = models.IntegerField(blank=True, null=True, default=None, verbose_name='تخفیف')

    class Meta:
        ordering = ('-created',)

    def __str__(self):
        return f'{self.user}'

    def get_total_price(self):
        total = sum(item.get_cost() for item in self.items.all())
        if self.discount:
            discount_price = (self.discount / 100) * total + 20000
            return int(total - discount_price)
        return total


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='order_items')
    price = models.IntegerField()
    quantity = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return str(self.id)

    def get_cost(self):
        return self.price * self.quantity


class PostPrice(models.Model):
    post_price = models.IntegerField(verbose_name='هزینه پست')

    def __str__(self):
        return str(self.post_price)
