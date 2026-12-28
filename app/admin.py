# #register models in admin.py
# from django.contrib import admin
# from .models.products import Product
# from .models.auth import User


from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User
from .models.products import Product

admin.site.register(User, UserAdmin)
admin.site.register(Product)