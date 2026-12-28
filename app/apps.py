"""APP SETTINGS: tells Django about our app named "core"."""
from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"  # for models with no id
    name = "app"
