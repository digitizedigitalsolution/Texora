from urllib.parse import quote
from django.conf import settings
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import BulkEnquiryForm, ContactForm
from .models import BulkEnquiry, Category, ContactMessage, Product

def home(request):
    category_map = {c.slug: c for c in Category.objects.filter(slug__in=['cotton-t-shirts', 'polo-t-shirts', 'hoodies', 'cotton-fabrics'])}
    return render(request, 'home.html', {
        'categories': [category_map[s] for s in ['cotton-t-shirts', 'polo-t-shirts', 'hoodies', 'cotton-fabrics'] if s in category_map],
        'featured': Product.objects.filter(active=True, featured=True).select_related('category')[:3],
    })

def about(request):
    return render(request, 'about.html')

def products(request):
    items = Product.objects.filter(active=True).select_related('category')
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')
    fabric = request.GET.get('fabric', '')
    size = request.GET.get('size', '')
    order = request.GET.get('sort', '')
    if query:
        items = items.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(fabric__icontains=query))
    if category:
        items = items.filter(category__slug=category)
    if fabric:
        items = items.filter(fabric=fabric)
    if size == 'Rolls':
        items = items.filter(sizes__icontains='Rolls')
    elif size:
        items = items.filter(Q(sizes__iexact=size) | Q(sizes__istartswith=size + ',') |
                             Q(sizes__iendswith=', ' + size) | Q(sizes__icontains=', ' + size + ','))
    if order == 'moq':
        items = items.order_by('moq', 'name')
    elif order == 'name':
        items = items.order_by('name')
    return render(request, 'products.html', {
        'products': items, 'categories': Category.objects.all(),
        'fabrics': Product.objects.filter(active=True).order_by('fabric').values_list('fabric', flat=True).distinct(),
        'sizes': ['S', 'M', 'L', 'XL', 'XXL', 'Rolls'],
    })

def product_detail(request, slug):
    product = get_object_or_404(Product.objects.select_related('category'), slug=slug, active=True)
    related = Product.objects.filter(active=True).exclude(pk=product.pk).select_related('category')[:3]
    return render(request, 'product_detail.html', {'product': product, 'related': related})

def manufacturing(request):
    return render(request, 'manufacturing.html')

def bulk_orders(request):
    product = Product.objects.filter(slug=request.GET.get('product', ''), active=True).first() if request.method == 'GET' else None
    initial = {'category': product.category_id, 'message': f'Enquiry for {product.name}'} if product else {}
    form = BulkEnquiryForm(request.POST if request.method == 'POST' else None, initial=initial)
    if request.method == 'POST' and form.is_valid():
        enquiry = form.save()
        request.session['bulk_enquiry_id'] = enquiry.pk
        return redirect('bulk_orders_success')
    return render(request, 'bulk_orders.html', {'form': form})

def bulk_orders_success(request):
    enquiry = BulkEnquiry.objects.filter(pk=request.session.get('bulk_enquiry_id')).first()
    message = ''
    if enquiry:
        message = (f'Bulk manufacturing enquiry\nName: {enquiry.name}\nCompany: {enquiry.company}'
                   f'\nEmail: {enquiry.email}\nPhone: {enquiry.phone}\nCountry: {enquiry.country}'
                   f'\nCategory: {enquiry.category}\nQuantity: {enquiry.quantity}'
                   f'\nFabric: {enquiry.fabric_requirements}\nCustomisation: {enquiry.customisation}'
                   f'\nMessage: {enquiry.message}')
    return render(request, 'success.html', {'kind': 'bulk', 'whatsapp_url': whatsapp_link(message)})

def contact(request):
    form = ContactForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        message = form.save()
        request.session['contact_message_id'] = message.pk
        return redirect('contact_success')
    return render(request, 'contact.html', {'form': form})

def contact_success(request):
    entry = ContactMessage.objects.filter(pk=request.session.get('contact_message_id')).first()
    message = f'General enquiry\nName: {entry.name}\nEmail: {entry.email}\nSubject: {entry.subject}\nMessage: {entry.message}' if entry else ''
    return render(request, 'success.html', {'kind': 'contact', 'whatsapp_url': whatsapp_link(message)})

def whatsapp_link(message):
    if not message:
        return ''
    number = ''.join(c for c in settings.CONTACT_PHONE if c.isdigit())
    return f'https://wa.me/{number}?text={quote(message, safe="")}'

GALLERY = [
    ('Factory', 'Sunlit Textile Atelier', 'atelier.png'),
    ('Manufacturing', 'Production Line', 'production.png'),
    ('Fabrics', 'Combed Cotton Swatches', 'swatches.png'),
    ('Products', '180 GSM Crew Neck', 'crew-neck.png'),
    ('Quality Control', 'Fabric GSM Inspection', 'specialist.png'),
    ('Packaging', 'Wholesale Export Packing', 'packaging.png'),
]

def gallery(request):
    selected = request.GET.get('category', '')
    entries = [{'category': c, 'title': t, 'image': f'images/{i}'} for c, t, i in GALLERY if not selected or c == selected]
    return render(request, 'gallery.html', {'entries': entries, 'categories': [c for c, _, _ in GALLERY], 'selected': selected})
