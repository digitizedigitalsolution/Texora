from django.db import migrations


def seed_catalogue(apps, schema_editor):
    Category = apps.get_model('catalogue', 'Category')
    Product = apps.get_model('catalogue', 'Product')
    categories = [
        ('Cotton T-Shirts', 'cotton-t-shirts', 'crew-neck.png'),
        ('Polo T-Shirts', 'polo-t-shirts', 'polo.png'),
        ('Hoodies', 'hoodies', 'hoodie.png'),
        ('Sweatshirts', 'sweatshirts', ''),
        ('Cotton Fabrics', 'cotton-fabrics', 'jersey.png'),
        ('Knitted Fabrics', 'knitted-fabrics', 'knit.png'),
    ]
    category_ids = {}
    for name, slug, image in categories:
        category, _ = Category.objects.get_or_create(slug=slug, defaults={'name': name, 'image': 'images/' + image if image else ''})
        category_ids[slug] = category.pk
    products = [
        ('Premium Cotton Crew Neck T-Shirt', 'premium-cotton-crew-neck', 'cotton-t-shirts',
         'Combed ring-spun jersey blank engineered for private-label collections.', '100% Cotton', 180, 100, 'pcs', 'S, M, L, XL, XXL', 'crew-neck.png', True),
        ('Classic Cotton Polo T-Shirt', 'classic-cotton-polo', 'polo-t-shirts',
         'Breathable honeycomb pique knit with flat-knit collar and two-button placket.', 'Cotton Pique', 220, 150, 'pcs', 'S, M, L, XL, XXL', 'polo.png', False),
        ('Premium Fleece Hoodie', 'premium-fleece-hoodie', 'hoodies',
         'Heavyweight brushed-back fleece with a double-lined hood and embroidery support.', 'Cotton Fleece', 360, 100, 'pcs', 'S, M, L, XL, XXL', 'hoodie.png', True),
        ('Custom Oversized T-Shirt', 'custom-oversized-t-shirt', 'cotton-t-shirts',
         'Boxy drop-shoulder silhouette in heavyweight dry-hand cotton jersey.', '100% Cotton', 240, 120, 'pcs', 'S, M, L, XL', 'oversized.png', False),
        ('Cotton Single Jersey Fabric', 'cotton-single-jersey', 'cotton-fabrics',
         'Enzyme-washed open-width cotton jersey bolts for cut-and-sew garment units.', '100% Cotton', 180, 300, 'kg', 'Open-Width Rolls', 'jersey.png', True),
        ('Premium Knitted Fabric', 'premium-knitted-fabric', 'knitted-fabrics',
         'French terry, interlock, and 2x2 rib knits for structured outerwear.', 'Knitted Blend', 300, 250, 'kg', 'Tubular Rolls, Open Rolls', 'knit.png', False),
    ]
    for name, slug, category, description, fabric, gsm, moq, unit, sizes, image, featured in products:
        Product.objects.get_or_create(slug=slug, defaults={
            'name': name, 'category_id': category_ids[category], 'description': description,
            'fabric': fabric, 'gsm': gsm, 'moq': moq, 'moq_unit': unit, 'sizes': sizes,
            'image': 'images/' + image, 'featured': featured,
        })


class Migration(migrations.Migration):
    dependencies = [('catalogue', '0001_initial')]
    operations = [migrations.RunPython(seed_catalogue, migrations.RunPython.noop)]
