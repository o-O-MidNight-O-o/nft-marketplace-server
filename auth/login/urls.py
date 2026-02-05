


from django.urls import path
from .views import UserApi

urlpatterns = [
    path('user/login/', UserApi.login),
    path('user/edit/', UserApi.edit),
    path('user/get/', UserApi.get_user),
    path('user/all/', UserApi.get_all_users),
    path('user/upload/',UserApi. profile_image),
    path('user/avatar/', UserApi.get_avatar),
    path('user/verify/', UserApi.verify_user),
    path('user/hash/', UserApi.is_deployed),
]