from django.core.management.base import BaseCommand
from mybeautyapp.models import User
from django.contrib.auth.hashers import make_password


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        # Check if admin already exists
        if not User.objects.filter(username="admin").exists():

            User.objects.create(
                username="admin",
                email="admin0523@gmail.com",
                password=make_password("admin123"),
                role="admin"
            )

            self.stdout.write(self.style.SUCCESS("Admin created successfully"))

        else:
            self.stdout.write(self.style.WARNING("Admin already exists"))