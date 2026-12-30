#create app urls.py file with path for product apis
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from app.apis.products import ProductDeleteViewSet, ProductListViewSet, ProductCreateViewSet, ProductUpdateViewSet,ProductUpdateViewSet

from app.apis.auth import RegisterView, LoginView

router = DefaultRouter()
router.register(r'products/', ProductListViewSet, basename='product')
router.register(r'products/create', ProductCreateViewSet, basename='product-create')
router.register(r'products/update/<uuid:uuid>', ProductUpdateViewSet, basename='product-update')
router.register(r'products/delete/<uuid:uuid>', ProductDeleteViewSet, basename='product-delete')
# router.register(r'users/register', RegisterView, basename='user-register')
# router.register(r'users/login', LoginView, basename='user-login')

urlpatterns = [
    path('', include(router.urls)),
]

urlpatterns = [
    path("users/register/", RegisterView.as_view(), name="user-register"),
    path("users/login/", LoginView.as_view(), name="user-login"),
    path("", include(router.urls)),
]