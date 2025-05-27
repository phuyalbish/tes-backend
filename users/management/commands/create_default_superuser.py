# import os

# from django.contrib.auth import get_user_model
# from django.core.management.base import BaseCommand


# class Command(BaseCommand):
#     help = "Create a default superuser"

#     def handle(self, *args, **kwargs):
#         User = get_user_model()
#         username = os.getenv("DJANGO_SUPERUSER_USERNAME")
#         password = os.getenv("DJANGO_SUPERUSER_PASSWORD")

#         if not User.objects.filter(email=email).exists():
#             User.objects.create_superuser(email=email, password=password)
#             self.stdout.write(
#                 self.style.SUCCESS(f"Successfully created superuser with email {email}")
#             )
