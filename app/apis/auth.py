# # create auth apis

# from django.http import request
# from rest_framework import generics
# from rest_framework.permissions import AllowAny
# from rest_framework.response import Response
# # from knox.models import AuthToken

# # Serializers of user model  register
# from ..serializers.auth import RegisterSerializer, UserSerializer
# class RegisterUserAPIView(generics.CreateAPIView):

#     serializer_class = RegisterSerializer
#     permission_classes = [AllowAny]

# # Serializers of user model  login
# class LoginUserAPIView(generics.GenericAPIView):

#     serializer_class = UserSerializer
#     permission_classes = [AllowAny]

#     # if request.method == 'POST':
#     #     serializer = self.get_serializer(data=request.data)
    
        
#     #     serializer.is_valid(raise_exception=True)

#     #     user = serializer.validated_data['user']

#     #     return Response({
#     #         "user": UserSerializer(user, context=self.get_serializer_context()).data,
#     #         "token": AuthToken.objects.create(user)[1]
#     #     })
#     # else:
#     #     return Response({"error": "Invalid request method."}, status=400)
    





#create apis GET, POST, PUT, DELETE for the product model
import uuid

from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser
from app.models.auth import User
from app.serializers.auth import UserSerializer

class UserListViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = []  # Allow any user (authenticated or not) to access this view

#Product POST Api
# class UserCreateViewSet(viewsets.ModelViewSet):
#     if request.method == 'POST':
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         user = serializer.save()
#         return Response({
#             "user": UserSerializer(user, context=self.get_serializer_context()).data,
#             "token": AuthToken.objects.create(user)[1]
#         })
#     queryset = User.objects.all()
#     serializer_class = UserSerializer
#     permission_classes = []  # Allow any user (authenticated or not) to access this view

# class UserUpdateViewSet(viewsets.ModelViewSet):
#     queryset = User.objects.all()  # Fetch the user by UUID
#     serializer_class = UserSerializer
#     permission_classes = []  # Only allow admin users to access this view

# class UserDeleteViewSet(viewsets.ModelViewSet):
#     queryset = User.objects.all()
#     serializer_class = UserSerializer
#     permission_classes = []  # Only allow admin users to access this view