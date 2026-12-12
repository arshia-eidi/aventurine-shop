from django.conf import settings
from django.test import Client, TestCase
from django.urls import reverse

from accounts.models import User, UserAddress
from cart.cart import CART_SESSION_ID
from products.models import Product
from .models import Order


class DemoCheckoutTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(phone='9120000001', password='test-only-password')
        cls.other = User.objects.create_user(phone='9120000002', password='test-only-password')
        cls.product = Product.objects.create(
            title='Demo bracelet', slug='demo-bracelet', price=1500, quantity=2,
        )
        addresses = dict(
            first_name='Demo', last_name='Buyer', state='Demo state', city='Demo city',
            address='A sample address', postal_code=1000000000, phone='09120000001',
        )
        cls.own_address = UserAddress.objects.create(user=cls.user, **addresses)
        cls.other_address = UserAddress.objects.create(user=cls.other, **addresses)

    def setUp(self):
        self.client.force_login(self.user)
        self.create_url = reverse('orders:order_create')
        self.add_url = reverse('cart:cart_add', args=[self.product.pk])
        self.remove_one_url = reverse('cart:cart_remove_one', args=[self.product.pk])

    def test_catalogue_search_renders(self):
        response = self.client.get(reverse('search'), {'search': 'bracelet'})
        self.assertContains(response, 'Demo bracelet')

    def test_get_does_not_change_cart_or_place_order(self):
        self.assertEqual(self.client.get(self.add_url).status_code, 405)
        self.assertEqual(self.client.get(self.create_url).status_code, 405)
        self.assertFalse(Order.objects.exists())

    def test_post_requires_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.user)
        self.assertEqual(client.post(self.add_url).status_code, 403)
        self.assertNotIn(CART_SESSION_ID, client.session)

    def test_quantity_never_becomes_negative_or_exceeds_available_stock(self):
        self.client.post(self.remove_one_url)
        self.assertFalse(self.client.session.get(CART_SESSION_ID))
        for _ in range(3):
            self.client.post(self.add_url)
        self.assertEqual(self.client.session[CART_SESSION_ID][str(self.product.pk)]['quantity'], 2)
        for _ in range(3):
            self.client.post(self.remove_one_url)
        self.assertFalse(self.client.session[CART_SESSION_ID])

    def test_checkout_only_accepts_current_users_address(self):
        self.client.post(self.add_url)
        response = self.client.post(self.create_url, {'shipping': self.other_address.pk})
        self.assertEqual(response.status_code, 404)
        self.assertFalse(Order.objects.exists())

    def test_empty_cart_does_not_create_order(self):
        self.assertRedirects(
            self.client.post(self.create_url, {'shipping': self.own_address.pk}),
            reverse('cart:detail'),
        )
        self.assertFalse(Order.objects.exists())

    def test_checkout_flow_creates_unpaid_order_and_clears_cart(self):
        self.client = Client(enforce_csrf_checks=True)
        self.client.force_login(self.user)
        product_url = reverse('products:product_detail', args=[self.product.pk, self.product.slug])
        self.assertContains(self.client.get(product_url), self.add_url)
        csrf = self.client.cookies[settings.CSRF_COOKIE_NAME].value
        self.client.post(self.add_url, {'csrfmiddlewaretoken': csrf})
        self.assertContains(self.client.get(reverse('cart:detail')), 'Demo bracelet')
        confirm_url = reverse('orders:order_confirm')
        self.assertContains(self.client.get(confirm_url), 'checkout-order')
        response = self.client.post(self.create_url, {
            'shipping': self.own_address.pk,
            'csrfmiddlewaretoken': csrf,
        })
        order = Order.objects.get()
        self.assertRedirects(response, reverse('orders:order_detail', args=[order.pk]))
        self.assertEqual(order.user, self.user)
        self.assertEqual(order.address, self.own_address)
        self.assertFalse(order.paid)
        self.assertEqual(order.items.get().price, self.product.price)
        self.assertFalse(self.client.session.get(CART_SESSION_ID))
