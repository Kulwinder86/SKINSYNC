from django.core.management.base import BaseCommand
from mybeautyapp.models import Product, ProductShade
class Command(BaseCommand):
    help = 'Seed blushes into the database'
    def handle(self, *args, **kwargs):
    # Data structure for new blushes
    # Each entry contains product info and a list of shades with all their attributes.
        blush_data = [
            {
                "product_info": {
                    "name": "Cream It Up Blush",
                    "brand": "Swiss Beauty",
                    "category": "Blush",
                    "price": 300,
                    "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1777379975/1153846e-26c7-41e3-a909-682a2621c8bf.png",
                    "ingredients": "Isododecane, Dimethicone, Magnesium Stearate, Hydrogenated Styrene/Isoprene Copolymer, Ethylhexyl Palmitate, Dimethicone Crosspolymer, Paraffinum Liquidum, Polyisobutene, Silica Dimethyl Silylate, Isopropyl Myristate, Petrolatum, Bis-Diglyceryl Polyacyladipate-1, Butyrospermum Parkii Butter, Propylparaben, CI 77891, CI 77491, CI 77492, CI 77499, CI 15850",
                    "finish": "matte",
                    "is_active": True,
                    "affiliate_link": "https://www.nykaa.com/swiss-beauty-cream-it-up-blusher-with-shea-butter/p/11772290?ptype=product&skuId=11772284&utm_source=chatgpt.com"
                },
                "shades": [
                    {
                        "shade_name": "02 Natural Flush",
                        "shade_hex_code": "#e48883",
                        "suitable_undertone": "neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "05 Cheek-O-Pink",
                        "shade_hex_code": "#d07485",
                        "suitable_undertone": "neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "01 Rosy Cheeks",
                        "shade_hex_code": "#e88482",
                        "suitable_undertone": "neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "03 Cheeky Peach",
                        "shade_hex_code": "#e27f7c",
                        "suitable_undertone": "neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "04 Copper Cheeks",
                        "shade_hex_code": "#e37e65",
                        "suitable_undertone": "neutral",
                        "suitable_for_sensitive": True
                    }
                ]
            },
            {
                "product_info": {
                    "name": "Face It Blush",
                    "brand": "Lakme",
                    "category": "Blush",
                    "price": 200,
                    "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1777397600/f9d26c48-4d4a-4449-b2f1-28580ae9ca73.png",
                    "ingredients": "Talc, Mica, Kaolin, Titanium Dioxide, Iron Oxides, Zinc Stearate, Dimethicone, Synthetic Fluorphlogopite, Tin Oxide, Fragrance, Vitamin E, Jojoba Oil, Almond Oil",
                    "finish": "natural",
                    "is_active": True,
                    "affiliate_link": "https://www.amazon.in/Lakme-Face-Blush-Flushed-Pink/dp/B0CMD51ZS4?source=ps-sl-shoppingads-lpcontext&ref_=fplfs&smid=A15APWRK6P7LBV&utm_source=chatgpt.com&th=1"
                },
                "shades": [
                    {
                        "shade_name": "Flushed Pink",
                        "shade_hex_code": "#d24e76",
                        "suitable_undertone": "neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "Peppy Peach",
                        "shade_hex_code": "#e04950",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "Perfect Plum",
                        "shade_hex_code": "#bc4968",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "Natural Rose",
                        "shade_hex_code": "#fe475b",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    }
                ]
            },
            {
                "product_info": {
                    "name": "Glow Serum Blush with Vitamin C & Rose Extract",
                    "brand": "Mamaearth",
                    "category": "Blush",
                    "price": 499,
                    "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1777398479/51ad47d2-bc79-48b2-8fb9-60eed440e6ed.png",
                    "ingredients": "Aqua, Cyclopentasiloxane, Trimethylsiloxysilicate, Cyclopentasiloxane (and) Disteardimonium Hectorite (and) Propylene Carbonate, Dimethicone, Cyclopentasiloxane (and) PEG/PPG-18/18 Dimethicone, Phenyl Trimethicone, Glycerin, PEG-10 Dimethicone, Sodium Chloride, Phenoxyethanol (and) Ethylhexylglycerin, Phenoxyethanol, Xanthan Gum, Perfume, Pentaerythrityl Tetra-di-t-butyl Hydroxyhydrocinnamate, Sodium Benzoate, Benzotriazolyl Dodecyl p-Cresol, Tocopheryl Acetate, Ascorbyl Tetraisopalmitate, Sodium Pyrrolidone Carboxylic Acid, Prunus Avium (Sweet Cherry) Fruit Extract, Disodium EDTA, CI 77891, CI 77499, CI 77491, CI 45410, CI 15850, CI 19140, CI 42090, CI 15850:1",
                    "finish": "dewy",
                    "is_active": True,
                    "affiliate_link": "https://www.amazon.in/Mamaearth-Serum-Blush-Vitamin-Extract/dp/B0F675629Q?source=ps-sl-shoppingads-lpcontext&ref_=fplfs&smid=A61C6NUFGVGS7&utm_source=chatgpt.com&th=1"
                },
                "shades": [
                    {
                        "shade_name": "Cherry Red",
                        "shade_hex_code": "#ba0c2f",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "Peach Passion",
                        "shade_hex_code": "#cf7b69",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "Rosy Flush",
                        "shade_hex_code": "#cf6f77",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    }
                ]
            },
            {
                "product_info": {
                    "name": "Noor Nikhaar Satin Cheek Tint",
                    "brand": "Forest Essentials",
                    "category": "Blush",
                    "price": 1250,
                    "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1777430467/3a4a77be-c1fc-4e5a-9f07-be0f1ff99f5e.png",
                    "ingredients": "Virgin Moringa Seed Oil (Moringa oleifera), Shat Dhaut Ghrita, Anantmool Root Extract (Hemidesmus indicus), Vetiver Root Extract (Vetiveria zizanioides), Turmeric Rhizome Extract (Curcuma longa), Aloe Vera Leaf Extract (Aloe barbadensis), Fermented Sweet Almond Oil, Fermented Argan Kernel Oil, Fermented Camellia Japonica Seed Oil, Castor Oil, Shea Butter, Bees Wax, Olive Oil Derived Emulsifiers, Mixed Tocopherol (Vitamin E), Aluminum Starch Octenylsuccinate, Red Clay, Isopropyl Myristate, Caprylic/Capric Triglyceride, Carnauba Wax, Microcrystalline Wax, Ceramide, CI 15850, Titanium Dioxide, CI 77491, CI 77492, CI 77499, Diisostearyl Malate",
                    "finish": "satin",
                    "is_active": True,
                    "affiliate_link": "https://www.nykaa.com/forest-essentials-noor-nikhaar-satin-cheek-tint/p/13897514?productId=13897514&skuId=13897509&pps=3"
                },
                "shades": [
                    {
                        "shade_name": "Gulaabi-Pink",
                        "shade_hex_code": "#b56c75",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "Gerua-Terracotta",
                        "shade_hex_code": "#b76e65",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "Khubani-Peach",
                        "shade_hex_code": "#c56859",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "Manikya-Ruby",
                        "shade_hex_code": "#985e74",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    }
                ]
            },
            {
                "product_info": {
                    "name": "Cloud Nine Niacinamide Glow Blush",
                    "brand": "SUGAR Cosmetics",
                    "category": "Blush",
                    "price": 599,
                    "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1777431366/2b6e7351-c545-4dfb-a0ee-d57611fdf98a.png",
                    "ingredients": "Polybutene, Isododecane , Stearalkonium Bentonite, Propylene Carbonate, Hydrogenated Polydecene, C12-15 Alkyl Benzoate, Ester Of Ethyl Olivate, Olive Oil Methyl Ester, Ozokerite Wax, Glycine Soja (Soyabean) Oil, Helianthus Annuus (Sunflower) Seed Oil, Brassica Campestris (Rapeseed) Seed Oil, Olea Europaea (Olive) Fruit Oil, Prunus Amygdalus Dulcis (Sweet Almond) Oil, Simmondsia Chinensis (Jojoba) Seed Oil, Sesamum Indicum (Sesame) Seed Oil, Phyllanthus Emblica (Amla) Fruit Extract, Tocopherol, Hyaluronic Acid, Tocopheryl Acetate (Vitamin E), Pentaerythrityl Tetra-Di-T-Butyl Hydroxyhydrocinnamate, Ascorbyl Tetraisopalmitate (Vitamin C), Kojic Acid, Niacinamide(Vitamin B3),  Octyldodecanol, Calcium Sulphate, Aluminium Hydroxide, CI 19140, CI 15850,CI 42090 : 2, CI 77491, CI 77499, CI 45410:2, CI 77492, CI 77891, CI 15850:1, Parfum",
                    "finish": "dewy",
                    "is_active": True,
                    "affiliate_link": "https://www.nykaa.com/sugar-cloud-nine-niacinamide-glow-blush/p/18129812?root=search&searchType=Popular+Products&suggestionType=product&ssp=2&tst=sugar+Cloud+Nine+Niacinamide+Glow+Blush&searchItem=SUGAR+Cloud+Nine+Niacinamide+Glow+Blush&sourcepage=Search+Page&searchRedirect=1&skuId=18129804"
                },
                "shades": [
                    {
                        "shade_name": "03 Merry Mauve",
                        "shade_hex_code": "#8f3c3a",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "04 Candy Pink",
                        "shade_hex_code": "#e5205f",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "05 Bingo Plum",
                        "shade_hex_code": "#6c2333",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "01 Bare Magic",
                        "shade_hex_code": "#bb4f60",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "02 Peachy Parade",
                        "shade_hex_code": "#e13d35",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    }
                ]
            },
            {
                "product_info": {
                    "name": "Contour De Force Mini Blush",
                    "brand": "SUGAR Cosmetics",
                    "category": "Blush",
                    "price": 375,
                    "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1777432095/81d906fa-f0c7-4f49-8c6a-54ff7d86b14e.png",
                    "ingredients": "Talc, Mica,Capric Triglyceride, Dimethiconol Stearate, Magnesium Myristate, Dimethicone, Trimethylsiloxysilicate, Caprylyl Glycol, Phenoxyethanol, Hexylene Glycol, Aluminum Hydroxide, Iron Oxides, Red 7 Lake, Yellow 5 Lake, Ultramarines, Blue 1 Lake.",
                    "finish": "matte",
                    "is_active": True,
                    "affiliate_link": "https://www.sugarcosmetics.com/products/contour-de-force-mini-blush"
                },
                "shades": [
                    {
                        "shade_name": "01 Peach Peak (Soft Peach Pink)",
                        "shade_hex_code": "#cb5d4e",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "02 Pink Pinnacle (Deep Rose)",
                        "shade_hex_code": "#aa5342",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "03 Mauve Marvel (Plum)",
                        "shade_hex_code": "#944f48",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    },
                    {
                        "shade_name": "04 Salmon Superstar (Warm Peach)",
                        "shade_hex_code": "#ba5d65",
                        "suitable_undertone": "Neutral",
                        "suitable_for_sensitive": True
                    }
                ]
            }
        ]

        print("Adding blushes into the database without deleting existing ones...")

        for item in blush_data:
            p_info = item["product_info"]
            
            # We use get_or_create to ensure we don't delete existing data and avoid duplicates.
            product, created = Product.objects.get_or_create(
                name=p_info["name"],
                brand=p_info["brand"],
                defaults={
                    "category": p_info["category"],
                    "price": p_info["price"],
                    "image_url": p_info["image_url"],
                    "ingredients": p_info["ingredients"],
                    "finish": p_info["finish"],
                    "is_active": p_info["is_active"],
                    "affiliate_link": p_info.get("affiliate_link", "")
                }
            )
            
            if created:
                print(f"Created new product: {product.brand} - {product.name}")
            else:
                print(f"Product already exists: {product.brand} - {product.name}")

            # Add shades for this product
            for s_info in item["shades"]:
                shade, s_created = ProductShade.objects.get_or_create(
                    product=product,
                    shade_name=s_info["shade_name"],
                    defaults={
                        "shade_hex_code": s_info["shade_hex_code"],
                        "suitable_undertone": s_info["suitable_undertone"],
                        "suitable_for_sensitive": s_info["suitable_for_sensitive"]
                    }
                )
                if s_created:
                    print(f"  + Added shade: {shade.shade_name}")
                else:
                    print(f"  - Shade already exists: {shade.shade_name}")

        print("Success! The blush data has been seeded successfully.")
