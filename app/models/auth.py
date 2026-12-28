from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid

class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=150, unique=True)
    first_name = models.CharField(max_length=30, blank=True)
    last_name = models.CharField(max_length=30, blank=True)
    phone_number = models.CharField(max_length=15, unique=True, blank=True)
    password = models.CharField(max_length=128)  # Django's default max_length for password is 128


    def __str__(self):
        return self.username

# """
# USER MODEL

# A model is a Python class that describes a database table.
#   class      -> table
#   attribute  -> column
#   object     -> row
# """
# import uuid  # Python's library for creating unique IDs

# from django.contrib.auth.models import AbstractUser
# from django.db import models


# # AbstractUser is Django's ready-made user. By inheriting from it we get
# # username, password, first_name, last_name, is_staff, is_active and more.
# # We only write what we want to change.
# class User(AbstractUser):
#     # Primary key: the value that identifies one row.
#     #   default=uuid.uuid4 -> Django calls this function for every new user
#     #                         (no brackets, we pass the function itself)
#     #   editable=False     -> nobody can change it in forms
#     id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

#     # unique=True -> the database refuses two users with the same email
#     email = models.EmailField(unique=True)  
#     username = models.CharField(max_length=150, unique=True)
#     first_name = models.CharField(max_length=30, blank=True)
#     last_name = models.CharField(max_length=30, blank=True)
#     phone_number = models.CharField(max_length=15, unique=True, blank=True)
#     password = models.CharField()



        return self.username