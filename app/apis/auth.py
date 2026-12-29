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
from rest_framework import generics, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response

from app.models.auth import User
from app.serializers.auth import UserSerializer


class RegisterView(generics.CreateAPIView):
    # Creates a regular user: is_staff is not annn serializer field, so it stays False
    serializer_class = UserSerializer
    authentication_classes = []
    permission_classes = [AllowAny]


class LoginView(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "user": UserSerializer(user).data})


# class UserListViewSet(viewsets.ModelViewSet):
#     queryset = User.objects.all().order_by("username")
#     serializer_class = UserSerializer
#     permission_classes = [IsAdminUser]
