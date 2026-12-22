from django import forms
from .models import BulkEnquiry, ContactMessage

class BulkEnquiryForm(forms.ModelForm):
    class Meta:
        model = BulkEnquiry
        fields = ['name', 'company', 'email', 'phone', 'country', 'category', 'quantity', 'fabric_requirements', 'customisation', 'message']
        labels = {'name': 'Full name', 'company': 'Company name', 'email': 'Email address', 'phone': 'Phone number',
                  'category': 'Product category', 'quantity': 'Estimated quantity', 'customisation': 'Customisation requirements',
                  'message': 'Additional message'}
        widgets = {field: forms.Textarea(attrs={'rows': 3}) for field in ['fabric_requirements', 'customisation', 'message']}

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        labels = {'name': 'Your name', 'email': 'Work email'}
        widgets = {'message': forms.Textarea(attrs={'rows': 5})}
