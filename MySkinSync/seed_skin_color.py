import os
import django

# Set up Django environment so the script can talk to your database
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "MySkinSync.settings")
django.setup()

from mybeautyapp.models import SkinColorReference

def seed_skin_colors():
    # The data transcribed from your image!
    shade_data = [
        ("Linen", "#e2c3be"),
        ("buttercream", "#e6c2b9"),
        ("porcelain", "#d2a297"),
        ("fair", "#cd9c9a"),
        ("chantilly", "#d7ad96"),
        ("Bamboo", "#d09f8d"),
        ("shell", "#e2af9e"),
        ("Nude", "#d69e8b"),
        ("acorn", "#da9e7f"),
        ("Warmvanilla", "#d0937b"),
        ("sand", "#C78870"),
        ("peach", "#d09585"),
        ("honey", "#c57d65"),
        ("ButterScotch", "#d28c6a"),
        ("wheat", "#a6644a"),
        ("golden", "#b56d54"),
        ("almond", "#bb7156"),
        ("saddle", "#b56d51"),
        ("walnut", "#9b5d46"),
        ("chestnut", "#a56349"),
        ("cashew", "#944d39"),
        ("cappucino", "#9c553f"),
        ("caramel", "#83422c"),
        ("mahagony", "#783e26"),
        ("earth", "#844127"),
        ("camel", "#783723"),
        ("mocha", "#77371e"),
        ("nutmeg", "#783725"),
        ("truffle", "#6b2f20"),
       ("sandalwood", "#451b0d"),
        ("hazelnut", "#5d2d1f"),
        ("russet", "#422219"),
        ("sepia", "#532614"),
        ("darkclove", "#5d2e1c"),
        ("deepcoffee", "#472b24"),
        ("cocoa", "#351f18"),
    ]

    print("Clearing old skin color data...")
    SkinColorReference.objects.all().delete()

    print("Inserting 36 new skin colors into the database...")
    for name, hex_val in shade_data:
        SkinColorReference.objects.create(
            skin_color_name=name, 
            hex_code=hex_val
        )

    print("Success! Your database is now populated.")

if __name__ == "__main__":
    seed_skin_colors()