from io import BytesIO

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw

from products.models import Category, Product


class Command(BaseCommand):
    help = 'Create a small fictional catalogue with generated placeholder images.'

    def handle(self, *args, **options):
        category, _ = Category.objects.get_or_create(slug='demo', defaults={'name': 'محصولات نمونه'})
        examples = (
            ('demo-bracelet', 'دستبند سبز', '#77928e', 180000),
            ('demo-necklace', 'گردنبند فیروزه‌ای', '#47868d', 240000),
            ('demo-ring', 'انگشتر یاسی', '#9a819e', 120000),
        )
        count = 0
        for slug, title, colour, price in examples:
            if Product.objects.filter(slug=slug).exists():
                continue
            product = Product(
                slug=slug, title=title, price=price, quantity=10,
                description='این محصول صرفاً برای نمایش فروشگاه ساخته شده است.',
            )
            image = Image.new('RGB', (600, 600), '#eae8e2')
            draw = ImageDraw.Draw(image)
            draw.ellipse((145, 145, 455, 455), fill=colour, outline='#4b4649', width=5)
            draw.ellipse((213, 213, 387, 387), fill='#eae8e2')
            stream = BytesIO()
            image.save(stream, 'PNG')
            product.main_image.save(f'{slug}.png', ContentFile(stream.getvalue()), save=False)
            product.save()
            product.categories.add(category)
            count += 1
        self.stdout.write(self.style.SUCCESS(f'Added {count} demo products.'))
