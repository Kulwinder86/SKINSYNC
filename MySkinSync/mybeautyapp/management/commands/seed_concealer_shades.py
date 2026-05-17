from django.core.management.base import BaseCommand
from mybeautyapp.models import Product, ProductShade

class Command(BaseCommand):
    help = 'Seed shades specifically for concealer products'

    def handle(self, *args, **kwargs):
        # IMPORTANT: Safely delete old concealer shades to prevent duplicates
        ProductShade.objects.filter(product__category="concealer").delete()

        try:
            # 1. Fetching the actual Product objects you seeded previously
            maybelline_concealer = Product.objects.get(
                name="Fit Me Oil Free Concealer", 
                brand="Maybelline"
            )
            lagirl_concealer = Product.objects.get(
                name="Pro Conceal HD", 
                brand="L.A. Girl"
            )
        except Product.DoesNotExist:
            self.stdout.write(self.style.ERROR(
                "Error: Base products not found. Please run your concealer seed file first!"
            ))
            return

        # 2. Define the shades
        shades = [
            # ── MAYBELLINE SHADES ──
            {
                "product": maybelline_concealer, 
                "shade_name": "001", 
                "shade_hex_code": "#fee3d8", 
                "suitable_undertone": "cool", 
                "suitable_for_sensitive": True 
            },
            {
                "product": maybelline_concealer, 
                "shade_name": "005", 
                "shade_hex_code": "#fbdbc6", 
                "suitable_undertone": "neutral", 
                "suitable_for_sensitive": True 
            },
            {
                "product": maybelline_concealer, 
                "shade_name": "010", 
                "shade_hex_code": "#ffd2ba", 
                "suitable_undertone": "cool", 
                "suitable_for_sensitive": True 
            },            {
                "product": maybelline_concealer, 
                "shade_name": "011", 
                "shade_hex_code": "#fddb95", 
                "suitable_undertone": "warm", 
                "suitable_for_sensitive": True 
            },            {
                "product": maybelline_concealer, 
                "shade_name": "015", 
                "shade_hex_code": "#fccead", 
                "suitable_undertone": "neutral", 
                "suitable_for_sensitive": True 
            },            {
                "product": maybelline_concealer, 
                "shade_name": "020", 
                "shade_hex_code": "#f9c498", 
                "suitable_undertone": "warm", 
                "suitable_for_sensitive": True 
            },            {
                "product": maybelline_concealer, 
                "shade_name": "022", 
                "shade_hex_code": "#f7c799", 
                "suitable_undertone": "warm", 
                "suitable_for_sensitive": True 
            },            {
                "product": maybelline_concealer, 
                "shade_name": "025", 
                "shade_hex_code": "#f7bda0", 
                "suitable_undertone": "neutral", 
                "suitable_for_sensitive": True 
            },            {
                "product": maybelline_concealer, 
                "shade_name": "030", 
                "shade_hex_code": "#eea773", 
                "suitable_undertone": "warm", 
                "suitable_for_sensitive": True 
            },            {
                "product": maybelline_concealer, 
                "shade_name": "035", 
                "shade_hex_code": "#e2a286", 
                "suitable_undertone": "cool", 
                "suitable_for_sensitive": True 
            },            {
                "product": maybelline_concealer, 
                "shade_name": "040", 
                "shade_hex_code": "#e49e6d", 
                "suitable_undertone": "warm", 
                "suitable_for_sensitive": True 
            },            {
                "product": maybelline_concealer, 
                "shade_name": "045", 
                "shade_hex_code": "#c97b4d", 
                "suitable_undertone": "neutral", 
                "suitable_for_sensitive": True 
            },            {
                "product": maybelline_concealer, 
                "shade_name": "050", 
                "shade_hex_code": "#b2714b", 
                "suitable_undertone": "cool", 
                "suitable_for_sensitive": True 
            },         
                  {
                "product": maybelline_concealer, 
                "shade_name": "055", 
                "shade_hex_code": "#ae6441", 
                "suitable_undertone": "cool", 
                "suitable_for_sensitive": True 
            },           
              {
                "product": maybelline_concealer, 
                "shade_name": "057", 
                "shade_hex_code": "#9f5d3a", 
                "suitable_undertone": "warm", 
                "suitable_for_sensitive": True 
            }, 
            {
                "product": maybelline_concealer, 
                "shade_name": "060", 
                "shade_hex_code": "#915940", 
                "suitable_undertone": "neutral", 
                "suitable_for_sensitive": True 
            },
             {
                "product": maybelline_concealer, 
                "shade_name": "065", 
                "shade_hex_code": "#7f4432", 
                "suitable_undertone": "cool", 
                "suitable_for_sensitive": True 
            },
             {
                "product": maybelline_concealer, 
                "shade_name": "070", 
                "shade_hex_code": "#784a33", 
                "suitable_undertone": "neutral", 
                "suitable_for_sensitive": True 
            },
            
            
            # ── L.A. GIRL SHADES ──
            {
            "product": lagirl_concealer,
            "shade_name": "Vanilla",
            "shade_hex_code": "#f5cbb7",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Cool Nude",
            "shade_hex_code": "#ddb18f",
            "suitable_undertone": "cool",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Bisque",
            "shade_hex_code": "#ddaa81",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Tawny",
            "shade_hex_code": "#ce986b",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Light Tan",
            "shade_hex_code": "#c08a65",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Suede",
            "shade_hex_code": "#9e724e",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Truffle",
            "shade_hex_code": "#584135",
            "suitable_undertone": "neutral",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Iridescent",
            "shade_hex_code": "#e5eaf8",
            "suitable_undertone": "cool",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Champagne",
            "shade_hex_code": "#d1b97b",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Porcelain",
            "shade_hex_code": "#ebbf9e",
            "suitable_undertone": "cool",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Light Ivory",
            "shade_hex_code": "#f5af84",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Classic Ivory",
            "shade_hex_code": "#f8c5ad",
            "suitable_undertone": "neutral",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Natural",
            "shade_hex_code": "#e9a77d",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Creamy Beige",
            "shade_hex_code": "#fdcba1",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Fairest",
            "shade_hex_code": "#f4d1b8",
            "suitable_undertone": "neutral",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Nude",
            "shade_hex_code": "#eda280",
            "suitable_undertone": "neutral",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Medium Bisque",
            "shade_hex_code": "#b17753",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Pure Beige",
            "shade_hex_code": "#f5bc90",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Buff",
            "shade_hex_code": "#d9a892",
            "suitable_undertone": "neutral",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Warm Sand",
            "shade_hex_code": "#e1ac8a",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Medium Beige",
            "shade_hex_code": "#dba877",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Almond",
            "shade_hex_code": "#e3a27a",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Cool Tan",
            "shade_hex_code": "#aa754e",
            "suitable_undertone": "cool",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Toast",
            "shade_hex_code": "#9f6949",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Warm Honey",
            "shade_hex_code": "#be744f",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Fawn",
            "shade_hex_code": "#b87d4f",
            "suitable_undertone": "neutral",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Toffee",
            "shade_hex_code": "#97623b",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Espresso",
            "shade_hex_code": "#a46f48",
            "suitable_undertone": "neutral",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Chestnut",
            "shade_hex_code": "#bc7e55",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Beautiful Bronze",
            "shade_hex_code": "#7b4b2d",
            "suitable_undertone": "warm",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Dark Cocoa",
            "shade_hex_code": "#8f654c",
            "suitable_undertone": "neutral",
            "suitable_for_sensitive": True
            },
            {
            "product": lagirl_concealer,
            "shade_name": "Mahogany",
            "shade_hex_code": "#6e5549",
            "suitable_undertone": "neutral",
            "suitable_for_sensitive": True
            }
        ]

        # 3. Save to database
        for data in shades:
            ProductShade.objects.create(**data)
            self.stdout.write(self.style.SUCCESS(f"✔ Added Shade → {data['shade_name']} for {data['product'].name}"))

        self.stdout.write(self.style.SUCCESS(f"\n✅ Seeding complete. {len(shades)} concealer shades added."))
