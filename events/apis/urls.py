


from django.urls import path
from .views import Event_apis

urlpatterns = [
    path('create/', Event_apis.create),
    path('edit/', Event_apis.edit),
    path('get/', Event_apis.get),
    path('all/', Event_apis.get_all),
    path('del/', Event_apis.delete),
    path('upload/', Event_apis.upload_image),
    path('img/', Event_apis.get_avatar),
]

