from django.db import models
from django.core.validators import FileExtensionValidator, MinValueValidator
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(unique=True)
    image = models.CharField(max_length=200, blank=True, help_text='Path relative to static, e.g. images/crew-neck.png')

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products')
    name = models.CharField(max_length=160)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    fabric = models.CharField(max_length=100)
    gsm = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    moq = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    moq_unit = models.CharField(max_length=12, default='pcs')
    sizes = models.CharField(max_length=120, blank=True)
    image = models.CharField(max_length=200, blank=True, help_text='Optional existing static image path')
    uploaded_image = models.FileField(upload_to='products/', blank=True, validators=[FileExtensionValidator(['jpg', 'jpeg', 'png', 'webp'])])
    featured = models.BooleanField(default=False)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('product_detail', args=[self.slug])

    @property
    def display_image_url(self):
        from django.templatetags.static import static
        return self.uploaded_image.url if self.uploaded_image else static(self.image) if self.image else ''

class BulkEnquiry(models.Model):
    name = models.CharField(max_length=120)
    company = models.CharField(max_length=160)
    email = models.EmailField()
    phone = models.CharField(max_length=40)
    country = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    fabric_requirements = models.TextField(blank=True)
    customisation = models.TextField(blank=True)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.company} — {self.category}'

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject
