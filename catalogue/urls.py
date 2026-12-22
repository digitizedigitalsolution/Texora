from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('products/', views.products, name='products'),
    path('products/<slug:slug>/', views.product_detail, name='product_detail'),
    path('manufacturing/', views.manufacturing, name='manufacturing'),
    path('bulk-orders/', views.bulk_orders, name='bulk_orders'),
    path('bulk-orders/received/', views.bulk_orders_success, name='bulk_orders_success'),
    path('gallery/', views.gallery, name='gallery'),
    path('contact/', views.contact, name='contact'),
    path('contact/received/', views.contact_success, name='contact_success'),
]
