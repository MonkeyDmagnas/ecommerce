# #create a serializers of user model with email, username, password and is_active fields
# from rest_framework import serializers
# from ..models.auth import User


# class UserSerializer(serializers.ModelSerializer):
    
#     class Meta:
#         model = User
#         fields = ['id', 'email', 'username', 'password', 'is_active', 'first_name', 'last_name', 'phone_number']
#         # extra_kwargs = {'password': {'write_only': True}}

#         """
# REGISTRATION SERIALIZER

# A serializer is a translator and a checker:
#   JSON from the client -> validated -> Python object saved in the database
#   Python object        -> JSON sent back to the client
# """
# from django.contrib.auth.password_validation import validate_password
# from rest_framework import serializers
# from rest_framework.validators import UniqueValidator

# from app.models.auth import User


# # ModelSerializer builds fields automatically from a model
# class RegisterSerializer(serializers.ModelSerializer):
#     # We declare email ourselves to add a case-insensitive check:
#     # "iexact" treats A@x.com and a@x.com as the same address
#     email = serializers.EmailField(
#         validators=[UniqueValidator(queryset=User.objects.all(), lookup="iexact")]
#     )

#     # write_only -> the client can send it, but it is never sent back
#     # trim_whitespace=False -> keep spaces that are part of the password
#     password = serializers.CharField(write_only=True, trim_whitespace=False)

#     class Meta:
#         model = User  # which model to use
#         fields = ["id", "username", "email", "password"]  # which columns

#     # validate() runs after each field has passed its own check.
#     # attrs is a dictionary of the cleaned data.
#     def validate(self, attrs):
#         # Django's strength rules (too short, too common, all numbers...)
#         # User(**attrs) is a temporary, unsaved user used for comparison
#         validate_password(attrs["password"], user=User(**attrs))
#         return attrs  # always return the data

#     # create() runs when serializer.save() is called for a new object
#     def create(self, validated_data):
#         # create_user HASHES the password. Never use create() for users,
#         # because it would store the password as plain text.
#         return User.objects.create_user(**validated_data)

from rest_framework import serializers

from app.models.auth import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["email", "username", "first_name", "last_name", "phone_number", "password"]