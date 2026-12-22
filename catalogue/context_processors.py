from django.conf import settings


def contact_details(request):
    return {'contact_phone': settings.CONTACT_PHONE, 'contact_email': settings.CONTACT_EMAIL}
