from django.core.management.base import BaseCommand
from mybeautyapp.models import Product, ProductShade


class Command(BaseCommand):
    help = 'Seed additional foundation products and their shades WITHOUT deleting existing data'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING("Starting foundation + shade seeding (existing data preserved)...\n"))

        products_data = [
            {
                "name": "Ace Of Face Foundation Stick",
                "brand": "SUGAR Cosmetics",
                "category": "foundation",
                "price": 1149,
                "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1778480746/116b3e7a-82b3-46a6-9979-6a2fb03aba63.png",
                "ingredients": "Phenyl Trimethicone, Titanium Dioxide (CI 77891), Caprylic/Capric Triglyceride, Ethylhexyl Methoxycinnamate, Pentylene Glycol, Silica, Dimethicone, Propanediol, Caprylyl Glycol, 1,2-Hexanediol, Ethylhexylglycerin, Illicium Verum (Anise) Fruit Extract, Macadamia Seed Oil Polyglyceryl-6 Esters Behenate, Mica (CI 77019), Iron Oxides (CI 77491, CI 77492, CI 77499)",
                "finish": "matte",
                "is_active": True,
                "affiliate_link": "https://www.nykaa.com/sugar-cosmetics-ace-of-face-foundation-stick/p/275374?root=search&searchType=Popular+Products&suggestionType=product&ssp=2&tst=sugar+ace+of+&searchItem=SUGAR+Ace+Of+Face+Foundation+Stick&sourcepage=home&searchRedirect=1&skuId=275368",
                "shades": [
                    {"shade_name": "07 Vanilla Latte ", "shade_hex_code": "#f3d3b9", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "10 Latte", "shade_hex_code": "#ecceb2", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "15 Cappuccino", "shade_hex_code": "#e4bcaa", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "17 Raf", "shade_hex_code": "#f2d5b5", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "20 Galao", "shade_hex_code": "#d3ab79", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "25 Macchiato", "shade_hex_code": "#dec09a", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "27 Vienna", "shade_hex_code": "#eec6a4", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "30 Chococcino", "shade_hex_code": "#e5c09d", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "35 Frappe", "shade_hex_code": "#e5bc9c", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "37 Freddo", "shade_hex_code": "#ebbc98", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "40 Breve", "shade_hex_code": "#cea078", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "42 Glace", "shade_hex_code": "#e8b88f", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "32 Cortado", "shade_hex_code": "#eabf97", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "47 Borgia", "shade_hex_code": "#e3b28e", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "48 Irish", "shade_hex_code": "#dca77e", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "50 Mocha", "shade_hex_code": "#c79667", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "52 Corretto", "shade_hex_code": "#d8a679", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "55 Americano", "shade_hex_code": "#c48a5e", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "60 Lungo ", "shade_hex_code": "#b77a4e", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                ],
            },
            {
                "name": "Ultra-Thin Second Skin Long Wear Foundation",
                "brand": "Insight Cosmetics ",
                "category": "foundation",
                "price": 240,
                "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1778483604/c743aea1-d0e0-4b59-a83b-8b281c38c8be.png",
                "ingredients": "Water (Aqua), Dimethicone, Cyclopentasiloxane, Titanium Dioxide (CI 77891), Iron Oxides (CI 77491, CI 77492, CI 77499), Glycerin, Silica, Talc, Phenoxyethanol, SPF 15 UV Filters",
                "finish": "matte",
                "is_active": True,
                "affiliate_link": "https://www.nykaa.com/insight-cosmetics-ultra-thin-second-skin-long-wear-foundation/p/475903?ptype=product&skuId=13908781&utm_source=chatgpt.com",
                "shades": [
                    {"shade_name": "03 Sunbeige", "shade_hex_code": "#d4ac78", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "LP05", "shade_hex_code": "#e1baa5", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "MN16", "shade_hex_code": "#c49f7d", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "LP08", "shade_hex_code": "#dabc9a", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "MN18", "shade_hex_code": "#c69f7e", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "LNP15", "shade_hex_code": "#cb9f84", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "MN20", "shade_hex_code": "#bd9271", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "Golden Honey", "shade_hex_code": "#ca9c84", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "Rose Beige", "shade_hex_code": "#cfa18a", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "Warm Nude", "shade_hex_code": "#d09e7b", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "LN13", "shade_hex_code": "#d3b28f", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "LN15", "shade_hex_code": "#c19b76", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "MNY16", "shade_hex_code": "#b99674", "suitable_undertone": "warm", "suitable_for_sensitive": True},                 
                ],
            },
            {
                "name": "High Coverage Liquid Foundation",
                "brand": "MARS",
                "category": "foundation",
                "price": 380,
                "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1778521290/0f78c343-bff6-4146-9bdd-232f4e7810b1.png",
                "ingredients": "mineral oil,dimethyl silicone oil, magnesium stearate titania, methylparaben, propylparaben, ferric oxide, glycero, water,magnesium sulfate,water,essence",
                "finish": "matte",
                "is_active": True,
                "affiliate_link": "https://www.nykaa.com/mars-high-coverage-liquid-foundation/p/11766576?ptype=product&skuId=11766570&utm_source=chatgpt.com",
                "shades": [
                    {"shade_name": "03", "shade_hex_code": "#f0cbb8", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "02", "shade_hex_code": "#edc8b3", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "01", "shade_hex_code": "#f1cab5", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "04", "shade_hex_code": "#dbb79d", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "05", "shade_hex_code": "#d8b096", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "06", "shade_hex_code": "#deb798", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "07", "shade_hex_code": "#b98e65", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "08", "shade_hex_code": "#a8805c", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "5.5", "shade_hex_code": "#dcaa75", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "6.5", "shade_hex_code": "#d6a675", "suitable_undertone": "neutral", "suitable_for_sensitive": True},                  
                ],
            },
            {
                "name": "Hydrating Foundation",
                "brand": "Kay Beauty",
                "category": "foundation",
                "price": 950,
                "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1778560856/5f652f5a-aae0-4300-9def-977ebd39825f.png",
                "ingredients": "Aqua, Cyclopentasiloxane, Talc, Isononyl Isononanoate, Butylene Glycol, Behenyl Dimethicone, Cetyl PEG/PPG-10.1 Dimethicone, Octyldodecanol, Disteardimonium Hectorite, Phenoxyethanol, Hydrogen Dimethicone, Sodium Dehydroacetate, Glycerin, Pentylene Glycol, Aluminium Hydroxide, Disodium EDTA, Triethoxycaprylylsilane, Citric Acid, Fructose, Sodium Hydroxide, Urea, Allantoin, Maltose, Mangifera Indica Seed Butter, Sodium Chloride, Sodium Lactate, Sodium PCA, Trehalose, Tropolone, Persea Gratissima Oil, Phytosterols, Glucose, Sodium Hyaluronate, Olea Europaea Fruit Oil, Sorbitan Oleate, Ascorbyl Palmitate, Tocopheryl Acetate",
                "finish": "dewy",
                "is_active": True,
                "affiliate_link":"https://www.nykaa.com/kay-beauty-hydrating-foundation/p/1229442?productId=1229442&pps=1&skuId=772967",
                "shades": [
                    {"shade_name": "180Y Deep", "shade_hex_code": "#b58449", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "175N Deep", "shade_hex_code": "#a17542", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "170Y Tan", "shade_hex_code": "#ae885c", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "155Y Tan", "shade_hex_code": "#d6aa74", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "110N Light", "shade_hex_code": "#e8ccb3", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "105Y Light", "shade_hex_code": "#e5cbb8", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "100P Light", "shade_hex_code": "#e5cec0", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "185P Deep", "shade_hex_code": "#ab7749", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "190Y Deep", "shade_hex_code": "#a9723e", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "195N Deep", "shade_hex_code": "#ad7b43", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "165N Tan", "shade_hex_code": "#c08a64", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "160P Tan", "shade_hex_code": "#dc9f74", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "150N Tan", "shade_hex_code": "#d2ab86", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "145N Medium", "shade_hex_code": "#e1b687", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "140P Medium", "shade_hex_code": "#e8b38f", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "135N Medium", "shade_hex_code": "#dbb78c", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "130Y Medium", "shade_hex_code": "#eec799", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "125Y Medium", "shade_hex_code": "#eac79f", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "120Y Light", "shade_hex_code": "#debd98", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "115P Light", "shade_hex_code": "#dbb9a7", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                ],
            },
            {
                "name": "Ace of Face Dewy Foundation",
                "brand": "SUGAR Cosmetics ",
                "category": "foundation",
                "price": 799,
                "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1778844112/60b4de77-1156-4858-b587-5f01890c3732.png",
                "ingredients": "Aqua, Cyclopentasiloxane, Titanium Dioxide, Mica, Propylene Glycol, Glycerin, Cyclohexasiloxane, Dimethicone, Isopropyl Myristate, Niacinamide, Ethylhexyl Palmitate, Ceresin, Synthetic Beeswax, Aluminum Distearate, Magnesium Sulfate, Magnesium Stearate, Magnesium Aluminum Silicate, Xanthan Gum, Hydrolyzed Collagen, Sodium Hyaluronate, Phenoxyethanol, Parfum, BHT",
                "finish": "dewy",
                "is_active": True,
                "affiliate_link": "https://www.nykaa.com/sugar-ace-of-face-dewy-foundation/p/19166383?productId=19166383&pps=1&skuId=19166373",
                "shades": [
                    {"shade_name": "Vanilla Latte", "shade_hex_code": "#dfb88e", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "Frappe", "shade_hex_code": "#d7a46d", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "Freddo", "shade_hex_code": "#d7a96d", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "Breve", "shade_hex_code": "#d7a874", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "Flat White", "shade_hex_code": "#e8be8c", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "Latte", "shade_hex_code": "#dcb683", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "Cappuccino", "shade_hex_code": "#e5c093", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "Raf", "shade_hex_code": "#e2bb82", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "Galao", "shade_hex_code": "#e3b77a", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "Vienna", "shade_hex_code": "#e0b789", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "Borgia", "shade_hex_code": "#e0a569", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                   
                ],
            },
            {
                "name": "Soft'Lit Naturally Luminous Foundation",
                "brand": "FENTY BEAUTY",
                "category": "foundation",
                "price": 5200,
                "image_url": "https://res.cloudinary.com/dgkpslrwv/image/upload/q_auto/f_auto/v1778996824/1a43e537-f928-4415-9b99-32945f986a7a.png",
                "ingredients": "Aqua/Water/Eau, Dimethicone, Butylene Glycol Dicaprylate/Dicaprate, Diphenylsiloxy Phenyl Trimethicone, Glycerin, Synthetic Fluorphlogopite, Cetyl Peg/Ppg-10/1 Dimethicone, Trisiloxane, Butylene Glycol, 1,2-Hexanediol, Trimethylsiloxysilicate, Disteardimonium Hectorite, Peg-10 Dimethicone, Polyphenylsilsesquioxane, Magnesium Sulfate, Dimethicone Crosspolymer, Caprylyl Methicone, Lauroyl Lysine, Triethoxycaprylylsilane, Aluminum Hydroxide, Polyhydroxystearic Acid, Ethylhexyl Palmitate, Isopropyl Myristate, Isostearic Acid, Lecithin, Terminalia Ferdinandiana Fruit Extract, Trisodium Ethylenediamine Disuccinate, Polyglyceryl-3 Polyricinoleate, Cyperus Rotundus Root Extract",
                "finish": "dewy",
                "is_active": True,
                "affiliate_link": "https://fentybeauty.com/en-in/products/softlit-naturally-luminous-longwear-foundation-280?utm_source=chatgpt.com&variant=42078268129325",
                "shades": [
                    {"shade_name": "100", "shade_hex_code": "#eeded0", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "110", "shade_hex_code": "#f5e4d3", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "120", "shade_hex_code": "#f2e1d8", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "125", "shade_hex_code": "#f2e1d8", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "130", "shade_hex_code": "#efddca", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "140", "shade_hex_code": "#f2d9c7", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "150", "shade_hex_code": "#f7e0cd", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "160", "shade_hex_code": "#efd8c4", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "170", "shade_hex_code": "#ecd6c5", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "175", "shade_hex_code": "#e5c9aa", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "185", "shade_hex_code": "#efd7c0", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "190", "shade_hex_code": "#e1c3b4", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "200", "shade_hex_code": "#e2c8af", "suitable_undertone": "cool", "suitable_for_sensitive": True},
                    {"shade_name": "210", "shade_hex_code": "#e4cbac", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "220", "shade_hex_code": "#dbbb9c", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "225", "shade_hex_code": "#f1cbb1", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "230", "shade_hex_code": "#e7caa6", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "235", "shade_hex_code": "#e0c099", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "240", "shade_hex_code": "#d6bca3", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "250", "shade_hex_code": "#ddba9a", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "260", "shade_hex_code": "#d6ac8f", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "265", "shade_hex_code": "#d2ae8e", "suitable_undertone": "olive", "suitable_for_sensitive": True},
                    {"shade_name": "280", "shade_hex_code": "#d6b99f", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "290", "shade_hex_code": "#dab089", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "295", "shade_hex_code": "#cba888", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "300", "shade_hex_code": "#bd9269", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "310", "shade_hex_code": "#b68e61", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "315", "shade_hex_code": "#cfa570", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "330", "shade_hex_code": "#ba9263", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "335", "shade_hex_code": "#bc9363", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "345", "shade_hex_code": "#c88e51", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "350", "shade_hex_code": "#b77b45", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "360", "shade_hex_code": "#c4a178", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "370", "shade_hex_code": "#b28d63", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "385", "shade_hex_code": "#a78864", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "390", "shade_hex_code": "#b88d63", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "400", "shade_hex_code": "#a87c56", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "410", "shade_hex_code": "#a67d55", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "420", "shade_hex_code": "#a6754c", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "425", "shade_hex_code": "#9f6b47", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "430", "shade_hex_code": "#977254", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "440", "shade_hex_code": "#9a5e28", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "445", "shade_hex_code": "#856244", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "450", "shade_hex_code": "#885d42", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "470", "shade_hex_code": "#71492f", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "480", "shade_hex_code": "#6f4830", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "485", "shade_hex_code": "#6f4830", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "490", "shade_hex_code": "#50352b", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                    {"shade_name": "495", "shade_hex_code": "#52382c", "suitable_undertone": "warm", "suitable_for_sensitive": True},
                    {"shade_name": "498", "shade_hex_code": "#42302a", "suitable_undertone": "neutral", "suitable_for_sensitive": True},
                ],
            },
        ]

        products_added = 0
        shades_added = 0

        for product_data in products_data:
            # Separate shades from product fields
            shades_list = product_data.pop("shades")

            # Use get_or_create to avoid duplicating existing products
            product_obj, created = Product.objects.get_or_create(
                name=product_data["name"],
                brand=product_data["brand"],
                defaults=product_data,
            )

            if created:
                products_added += 1
                self.stdout.write(self.style.SUCCESS(
                    f"  ✔ Added Product → {product_obj.brand} - {product_obj.name}"
                ))
            else:
                self.stdout.write(self.style.WARNING(
                    f"  ⏩ Skipped (exists) → {product_obj.brand} - {product_obj.name}"
                ))

            # Seed shades for this product
            for shade_data in shades_list:
                shade_obj, shade_created = ProductShade.objects.get_or_create(
                    product=product_obj,
                    shade_name=shade_data["shade_name"],
                    defaults={
                        "shade_hex_code": shade_data["shade_hex_code"],
                        "suitable_undertone": shade_data["suitable_undertone"],
                        "suitable_for_sensitive": shade_data["suitable_for_sensitive"],
                    },
                )
                if shade_created:
                    shades_added += 1
                    self.stdout.write(self.style.SUCCESS(
                        f"      ✔ Shade → {shade_data['shade_name']}"
                    ))
                else:
                    self.stdout.write(self.style.WARNING(
                        f"      ⏩ Shade exists → {shade_data['shade_name']}"
                    ))

        self.stdout.write(self.style.SUCCESS(
            f"\n✅ Seeding complete! {products_added} new products and {shades_added} new shades added."
        ))
