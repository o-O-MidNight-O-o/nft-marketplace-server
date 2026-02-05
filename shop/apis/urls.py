


from django.urls import path
from .views import Shop_apis, SupplierAPI

urlpatterns = [
    path('sup/create/', SupplierAPI.create),
    path('sup/edit/', SupplierAPI.edit),
    path('sup/get/', SupplierAPI.get),
    path('sup/all/', SupplierAPI.all),
    path('sup/avatar/', SupplierAPI.get_avatar),
    path('sup/doc/', SupplierAPI.get_document),
    path('sup/active/', SupplierAPI.activate),
    path('sup/del/', SupplierAPI.delete),
    # path('sup/upload/', SupplierAPI.profile_image),

    path('shop/create/', Shop_apis.create),
    path('shop/edit/', Shop_apis.edit),
    path('shop/get/', Shop_apis.get),
    path('shop/all/', Shop_apis.get_all),
    path('shop/del/', Shop_apis.delete),
    path('shop/active/', Shop_apis.activate),
    # path('shop/upload/', Shop_apis.upload_image),
    # path('shop/img/', Shop_apis.get_avatar),
]