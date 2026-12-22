from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import BulkEnquiry, Category, ContactMessage, Product


class PlatformTests(TestCase):
    def test_admin_dashboard_and_product_management(self):
        user = get_user_model().objects.create_superuser(username='testadmin', password='test-password')
        self.client.force_login(user)
        response = self.client.get(reverse('admin:index'))
        self.assertContains(response, 'Wholesale overview')
        self.assertContains(response, reverse('admin:catalogue_product_add'))
        self.assertEqual(self.client.get(reverse('admin:catalogue_product_changelist')).status_code, 200)
        self.assertEqual(self.client.get(reverse('admin:catalogue_product_add')).status_code, 200)

    def test_public_pages_render(self):
        for name in ['home', 'about', 'products', 'manufacturing', 'bulk_orders', 'gallery', 'contact']:
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_catalogue_and_details(self):
        product = Product.objects.get(slug='premium-cotton-crew-neck')
        response = self.client.get(reverse('products'), {'category': 'hoodies'})
        self.assertContains(response, 'Premium Fleece Hoodie')
        self.assertNotContains(response, 'Premium Cotton Crew Neck T-Shirt')
        self.assertContains(self.client.get(product.get_absolute_url()), '180 GSM')
        self.assertEqual(self.client.get(reverse('product_detail', args=['missing'])).status_code, 404)

    def test_search_and_size_filters(self):
        response = self.client.get(reverse('products'), {'q': 'hoodie', 'size': 'XL'})
        self.assertContains(response, 'Premium Fleece Hoodie')
        response = self.client.get(reverse('products'), {'q': 'hoodie', 'size': 'Rolls'})
        self.assertContains(response, 'No matching products')

    def test_bulk_enquiry_is_saved(self):
        category = Category.objects.get(slug='hoodies')
        response = self.client.post(reverse('bulk_orders'), {
            'name': 'Buyer', 'company': 'Example', 'email': 'buyer@example.com',
            'phone': '123456789', 'country': 'India', 'category': category.pk,
            'quantity': 200, 'fabric_requirements': '360 GSM',
        })
        self.assertRedirects(response, reverse('bulk_orders_success'))
        self.assertEqual(BulkEnquiry.objects.get().quantity, 200)

    def test_invalid_enquiry_is_not_saved(self):
        response = self.client.post(reverse('bulk_orders'), {'email': 'invalid', 'quantity': 0})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)
        self.assertFalse(BulkEnquiry.objects.exists())

    def test_product_quote_prefills(self):
        response = self.client.get(reverse('bulk_orders'), {'product': 'premium-fleece-hoodie'})
        self.assertIn('Premium Fleece Hoodie', response.context['form'].initial['message'])

    def test_contact_message_is_saved(self):
        response = self.client.post(reverse('contact'), {
            'name': 'Buyer', 'email': 'buyer@example.com', 'subject': 'Swatches', 'message': 'Please share a swatch book.',
        })
        self.assertRedirects(response, reverse('contact_success'))
        self.assertEqual(ContactMessage.objects.get().subject, 'Swatches')

    def test_gallery_filter(self):
        response = self.client.get(reverse('gallery'), {'category': 'Packaging'})
        self.assertContains(response, 'Wholesale Export Packing')
        self.assertNotContains(response, 'Sunlit Textile Atelier')
