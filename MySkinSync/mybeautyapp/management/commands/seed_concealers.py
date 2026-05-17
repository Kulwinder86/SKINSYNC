# yourapp/management/commands/seed_products.py

from django.core.management.base import BaseCommand
from mybeautyapp.models import Product  

class Command(BaseCommand):
    help = 'Seed foundation products into the database'

    def handle(self, *args, **kwargs):
        Product.objects.filter(category="concealer").delete()

        products = [
            # ── CONCEALERS ─────────────────────────────────────────────
            {
                "name": "Fit Me Oil Free Concealer",
                "brand": "Maybelline",
                "category": "concealer",
                "price": 400,
                "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1775623824/bbc5003a-c8e1-4631-82d9-37fd6d4aa3f2.png",
                "ingredients":"Water, Cyclopentasiloxane, Hydrogenated Polyisobutene, Glycerin, Titanium Dioxide, Iron Oxides, Silica, Tocopherol, Chamomile Extract, Phenoxyethanol",
                "finish": "matte",
                "is_active": True,
            },
            {
                "name": "Pro Conceal HD",
                "brand": "L.A. Girl",
                "category": "concealer",
                "price": 750,
                "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1775626020/bdea67d2-7b24-4de3-bd7c-822618e91fb4.png",
                "ingredients":"Water, Cyclopentasiloxane, Cyclohexasiloxane, Cera Alba, Propylene Glycol, Sodium Hyaluronate, Tocopheryl Acetate, Chamomilla Recutita Flower Extract, Titanium Dioxide, Iron Oxides, Phenoxyethanol",
                "finish": "dewy",
                "is_active": True,
            },

        ]

        for data in products:
            Product.objects.create(**data)
            self.stdout.write(self.style.SUCCESS(f"✔ Added → {data['brand']} - {data['name']}"))

        self.stdout.write(self.style.SUCCESS(f"\n✅ Seeding complete. {len(products)} products added."))