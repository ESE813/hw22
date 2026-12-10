from django.core.management import BaseCommand

from users.models import User


class Command(BaseCommand):
    def handle(self, *args, **options):
        user = User.objects.create(eemail='msp.py-project.1@yandex.ru')
        user.set_password('12345msp')
        user.is_active = True
        user.is_staff = True
        user.is_superuser = True
        user.save()

