"""APP SETTINGS: tells Django about our app named "app"."""
from django.apps import AppConfig


class AppConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"  # for models with no id
    name = "app"
