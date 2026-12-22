from django import template
from django.urls import reverse
from catalogue.models import Product, Category, BulkEnquiry, ContactMessage

register = template.Library()


@register.simple_tag
def dashboard_cards(user):
    cards = []
    for model, label, route in [
        (Product, 'Products', 'catalogue_product'),
        (Category, 'Categories', 'catalogue_category'),
        (BulkEnquiry, 'Bulk enquiries', 'catalogue_bulkenquiry'),
        (ContactMessage, 'Contact messages', 'catalogue_contactmessage'),
    ]:
        name = model._meta.model_name
        if user.has_perm(f'catalogue.view_{name}') or user.has_perm(f'catalogue.change_{name}'):
            cards.append({'label': label, 'count': model.objects.count(),
                          'url': reverse(f'admin:{route}_changelist'),
                          'add_url': reverse(f'admin:{route}_add') if user.has_perm(f'catalogue.add_{name}') else ''})
    return cards
