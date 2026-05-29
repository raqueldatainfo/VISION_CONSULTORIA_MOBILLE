import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")

import django
from django.contrib.auth import get_user_model

django.setup()

User = get_user_model()

SUPERUSER_EMAIL = os.getenv("DJANGO_SUPERUSER_EMAIL", "admin@example.com")
SUPERUSER_USERNAME = os.getenv("DJANGO_SUPERUSER_USERNAME", "admin")
SUPERUSER_PASSWORD = os.getenv("DJANGO_SUPERUSER_PASSWORD", "Admin123456")

if __name__ == "__main__":
    if User.objects.filter(username=SUPERUSER_USERNAME).exists():
        print(f"Superusuário '{SUPERUSER_USERNAME}' já existe.")
    else:
        User.objects.create_superuser(
            username=SUPERUSER_USERNAME,
            email=SUPERUSER_EMAIL,
            password=SUPERUSER_PASSWORD,
        )
        print(f"Superusuário '{SUPERUSER_USERNAME}' criado com sucesso.")
