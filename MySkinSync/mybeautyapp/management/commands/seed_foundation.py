# yourapp/management/commands/seed_products.py

from django.core.management.base import BaseCommand
from mybeautyapp.models import Product  

class Command(BaseCommand):
    help = 'Seed foundation products into the database'

    def handle(self, *args, **kwargs):
        # Clear existing products (optional)
        Product.objects.all().delete()

        products = [
            # ── FOUNDATIONS ─────────────────────────────────────────────
            {
                "name": "Fit Me Matte + Poreless Foundation Makeup",
                "brand": "Maybelline",
                "category": "foundation",
                "price": 450,
                "image_url": "https://example.com/images/fenty-foundation.jpg",
                "ingredients": "Water, Cyclohexasiloxane, Cyclopentasiloxane, Dimethicone, Nylon-12,Glycerin, Silica, Titanium Dioxide, Iron Oxides, Tocopherol, Phenoxyethanol",
                "finish": "matte",
                "is_active": True,
            },
            {
                "name": "Fit Me Dewy + Smooth Foundation Makeup",
                "brand": "Maybelline",
                "category": "foundation",
                "price": 1000,
                "image_url": "https://example.com/images/maybelline-fitme.jpg",
                "ingredients": "Octinoxate, Water, Cyclopentasiloxane, Dimethicone,Glycerin, Tocopherol, Ascorbyl Palmitate,Titanium Dioxide, Iron Oxides",
                "finish": "dewy",
                "is_active": True,
            },        
                  
        ]

        for data in products:
            Product.objects.create(**data)
            self.stdout.write(self.style.SUCCESS(f"✔ Added → {data['brand']} - {data['name']}"))

        self.stdout.write(self.style.SUCCESS(f"\n✅ Seeding complete. {len(products)} products added."))