import io

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw, ImageFont

from products.models import Category

CATEGORIES = [
    ('Fruits', '#e53935'),
    ('Vegetables', '#43a047'),
    ('Dairy', '#1e88e5'),
    ('Bakery', '#fb8c00'),
    ('Beverages', '#8e24aa'),
    ('Snacks', '#fdd835'),
    ('Meat', '#6d4c41'),
    ('Crockery', '#00897b'),
    ('Grocery', '#3949ab'),
    ('Personal Care', '#d81b60'),
]


def make_image(name, color):
    img = Image.new('RGB', (400, 400), color)
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default(size=44)
    draw.text((200, 200), name, fill='white', font=font, anchor='mm')
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    return ContentFile(buf.getvalue())


class Command(BaseCommand):
    help = '10 sample categories banata hai (jo pehle se hain unhein chhor deta hai)'

    def handle(self, *args, **options):
        created = 0
        for name, color in CATEGORIES:
            if Category.objects.filter(category_name__iexact=name).exists():
                continue
            category = Category(category_name=name)
            filename = name.lower().replace(' ', '_') + '.png'
            category.category_image.save(filename, make_image(name, color), save=True)
            created += 1
        self.stdout.write(self.style.SUCCESS(
            f'{created} nayi categories bani. Total: {Category.objects.count()}'
        ))