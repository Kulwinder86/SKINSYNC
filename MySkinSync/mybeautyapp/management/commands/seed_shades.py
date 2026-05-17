from django.core.management.base import BaseCommand
from mybeautyapp.models import Product, ProductShade

class Command(BaseCommand):
    help = 'Seed shades for foundation products into the database'

    def handle(self, *args, **kwargs):
        # Optional: clear existing shades before seeding to avoid duplicates
        ProductShade.objects.all().delete()

        try:
            # Method 1: Fetching the actual Product objects
            maybelline_fit_me_matte = Product.objects.get(
                name="Fit Me Matte + Poreless Foundation Makeup", 
                brand="Maybelline"
            )
            maybelline_fit_me_dewy = Product.objects.get(
                name="Fit Me Dewy + Smooth Foundation Makeup", 
                brand="Maybelline"
            )
        except Product.DoesNotExist:
            self.stdout.write(self.style.ERROR(
                "Error: Base products not found. Please run your product seed file first!"
            ))
            return

        shades = [
            # ── SHADES FOR MATTE FOUNDATION ────────────────────────────
            {
                "product": maybelline_fit_me_matte, 
                "shade_name": "102",
                "shade_hex_code": "#ffeae3",
                "suitable_undertone":"neutral",
                "suitable_for_sensitive": True
            },
            {
                "product": maybelline_fit_me_matte,
                "shade_name": "105",
                "shade_hex_code": "#ffe1c9",
                "suitable_undertone": "cool",
                "suitable_for_sensitive": True
            },
            {
                "product": maybelline_fit_me_matte,
                "shade_name": "110",
                "shade_hex_code": "#ffecd9",
                "suitable_undertone": "warm",
                "suitable_for_sensitive": True
            },{
                "product": maybelline_fit_me_matte,
                "shade_name": "112",
                "shade_hex_code": "#ffdec9",
                "suitable_undertone": "neutral",
                "suitable_for_sensitive": True
            },{
                "product": maybelline_fit_me_matte,
                "shade_name": "115",
                "shade_hex_code": "#f3d7c7",
                "suitable_undertone": "cool",
                "suitable_for_sensitive": True
            },{
                "product": maybelline_fit_me_matte,
                "shade_name": "118",
                "shade_hex_code": "#ebc5ac",
                "suitable_undertone": "warm",
                "suitable_for_sensitive": True
            },
    
            {"product": maybelline_fit_me_matte, 
            "shade_name": "120", 
            "shade_hex_code": "#e8c4a6", 
            "suitable_undertone": "neutral", 
            "suitable_for_sensitive": True},

    {"product": maybelline_fit_me_matte, "shade_name": "122", "shade_hex_code": "#fdc295", "suitable_undertone": "cool", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "124", "shade_hex_code": "#ebc196", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "125", "shade_hex_code": "#e9bf99", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "128", "shade_hex_code": "#eac0ac", "suitable_undertone": "warm", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "130", "shade_hex_code": "#eab59c", "suitable_undertone": "cool", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "220", "shade_hex_code": "#ebc0a5", "suitable_undertone": "warm", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "222", "shade_hex_code": "#fab791", "suitable_undertone": "cool", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "228", "shade_hex_code": "#e69e91", "suitable_undertone": "warm", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "230", "shade_hex_code": "#edb89d", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "235", "shade_hex_code": "#dba58e", "suitable_undertone": "cool", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "238", "shade_hex_code": "#daa58d", "suitable_undertone": "warm", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "242", "shade_hex_code": "#df9175", "suitable_undertone": "cool", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "245", "shade_hex_code": "#d99a81", "suitable_undertone": "cool, neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "310", "shade_hex_code": "#e9b7a6", "suitable_undertone": "warm", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "312", "shade_hex_code": "#d89877", "suitable_undertone": "warm", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "320", "shade_hex_code": "#de9979", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "322", "shade_hex_code": "#dfa28a", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "330", "shade_hex_code": "#ce896c", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "332", "shade_hex_code": "#cb8764", "suitable_undertone": "warm", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "334", "shade_hex_code": "#c3805b", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "335", "shade_hex_code": "#c98660", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "338", "shade_hex_code": "#bd7a5d", "suitable_undertone": "cool", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "340", "shade_hex_code": "#c9825f", "suitable_undertone": "warm", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "355", "shade_hex_code": "#cb8263", "suitable_undertone": "cool", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "356", "shade_hex_code": "#a96345", "suitable_undertone": "warm", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "358", "shade_hex_code": "#cc7c5d", "suitable_undertone": "cool", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "360", "shade_hex_code": "#954c33", "suitable_undertone": "warm", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "362", "shade_hex_code": "#9e624b", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "365", "shade_hex_code": "#7d5c4d", "suitable_undertone": "cool", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "368", "shade_hex_code": "#8b5039", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "370", "shade_hex_code": "#714433", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "375", "shade_hex_code": "#734230", "suitable_undertone": "cool", "suitable_for_sensitive": True},
    {"product": maybelline_fit_me_matte, "shade_name": "380", "shade_hex_code": "#533417", "suitable_undertone": "cool", "suitable_for_sensitive": True},

            
            # ── SHADES FOR DEWY FOUNDATION ──────────────────────────────
{ "product": maybelline_fit_me_dewy, "shade_name": "110", "shade_hex_code": "#ffecD9", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "115", "shade_hex_code": "#f3d7c7", "suitable_undertone": "neutral", "suitable_for_sensitive":True },
{ "product": maybelline_fit_me_dewy, "shade_name": "118", "shade_hex_code": "#ebc5ad", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "120", "shade_hex_code": "#e8c4a6", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "125", "shade_hex_code": "#e9bf9a", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "128", "shade_hex_code": "#cc9d69", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "130", "shade_hex_code": "#eab59c", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "210", "shade_hex_code": "#eab992", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "220", "shade_hex_code": "#f7b886", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "225", "shade_hex_code": "#eeb390", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "230", "shade_hex_code": "#eab08d", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "235", "shade_hex_code": "#ecb59a", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "240", "shade_hex_code": "#e4a87f", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "310", "shade_hex_code": "#e29c76", "suitable_undertone": "cool", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "315", "shade_hex_code": "#d89876", "suitable_undertone": "neutral", "suitable_for_sensitive":True },
{ "product": maybelline_fit_me_dewy, "shade_name": "322", "shade_hex_code": "#db9775", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "330", "shade_hex_code": "#d99358", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "355", "shade_hex_code": "#c47e5a", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "360", "shade_hex_code": "#8c503b", "suitable_undertone": "warm", "suitable_for_sensitive": True },
{ "product": maybelline_fit_me_dewy, "shade_name": "375", "shade_hex_code": "#533417", "suitable_undertone": "warm", "suitable_for_sensitive": True },
            ]

        # Loop through and create each shade in the database
        for data in shades:
            ProductShade.objects.create(**data)
            self.stdout.write(self.style.SUCCESS(f"✔ Added Shade → {data['shade_name']} for {data['product'].name}"))

        self.stdout.write(self.style.SUCCESS(f"\n✅ Seeding complete. {len(shades)} shades added."))
