


import json
from urllib import response
import requests
from rest_framework.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_400_BAD_REQUEST, HTTP_401_UNAUTHORIZED, HTTP_403_FORBIDDEN, HTTP_404_NOT_FOUND, HTTP_406_NOT_ACCEPTABLE
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.conf import settings
import datetime
from .models import Suppliers, Shop
from bson import json_util
from mongoengine import *

example_col_creator_ver=settings.EXAMPLE_COLLECTION_CREATOR_VERIFY
local_col_creator_ver=settings.LOCALHOST_COLLECTION_CREATOR_VERIFY
example_col_ver=settings.EXAMPLE_COLLECTION_VERIFY
local_col_ver=settings.LOCALHOST_COLLECTION_VERIFY
# ====================================SUPPLIERS=====================================

class SupplierAPI:
    @api_view(['POST'])
    def create(request):
        response = Response()
        first_name = request.data['first_name']
        last_name = request.data['last_name']
        phone_number = request.data['phone_number']
        address = request.data['address']
        path = request.data['avatar']
        path_b = request.data['document']
        extra = request.data['extra']

        new_extra = json.loads(extra)
        if request.data:
            sup = Suppliers(first_name=first_name,last_name=last_name,phone_number=phone_number,address=address, joined_at=datetime.datetime.now(), updated_at=datetime.datetime.now(), extra=new_extra)
            sup.avatar.put(path, file_name=phone_number+'_'+'avatar')
            sup.document.put(path_b, file_name=phone_number+'_'+'doc')
            sup.save()
            response.data = {"message": "Supplier Created Successfully", "data": json.loads(sup.to_json())}
            response.status_code = HTTP_201_CREATED
        else:
            response.data = {"message": "Please Enter Valid Data"}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def edit(request):
        response = Response()
        s_id = request.data['supplier_id']
        extra = request.data['extra']
        new_extra = json.loads(extra)
        sup = Suppliers.objects(id=s_id)
        if sup:
            Suppliers.objects(id=s_id).update(__raw__={'$set': {'extra':new_extra, 'updated_at':datetime.datetime.now()}})
            sup = Suppliers.objects(id=s_id)
            response.data = {"message": "Supplier Updated Successfully", "data": json.loads(sup.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Please Enter A Valid SupplierID"}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def get(request):
        response = Response()
        s_id = request.data['supplier_id']
        if s_id:
            sup = Suppliers.objects(id=s_id)
            if sup:
                response.data = {"message": "Supplier Fetched Successfully", "data": json.loads(sup.to_json())}
                response.status_code = HTTP_200_OK
            else:
                response.data = {"message": "No Supplier Found", "data":[]}
                response.status_code = HTTP_404_NOT_FOUND
        else:
            response.data = {"message": "Please Enter A Valid SupplierID"}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['GET'])
    def all(request):
        response = Response()
        sups = Suppliers.objects
        if sups:
            response.data = {"message": "Suppliers Fetched Successfully", "data": json.loads(sups.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Supplier Found", "data":[]}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def get_avatar(request):
        response = Response()
        s_id = request.data['supplier_id']
        sup = Suppliers.objects(id=s_id).first()
        if sup:
            sup.avatar.read()
            response.data = {"message": "Fetched Successfully", "data": []}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Something Went Wrong", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def get_document(request):
        response = Response()
        s_id = request.data['supplier_id']
        sup = Suppliers.objects(id=s_id).first()
        if sup:
            sup.document.read()
            response.data = {"message": "Fetched Successfully", "data": []}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Something Went Wrong", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def activate(request):
        response = Response()
        s_id = request.data['supplier_id']
        state = request.data['activate/deactivate']
        sup = Suppliers.objects(id=s_id)
        if sup:
            if state == "activate":
                Suppliers.objects(id=s_id).update(__raw__={'$set': {'updated_at': datetime.datetime.now(), 'is_active':True}})
                response.data = {"message": "Supplier Activated Successfully", "data": json.loads(sup.to_json())}
                response.status_code = HTTP_200_OK
            if state == "deactivate":
                Suppliers.objects(id=s_id).update(__raw__={'$set': {'updated_at': datetime.datetime.now(), 'is_active':False}})
                response.data = {"message": "Supplier Deactivated Successfully", "data": json.loads(sup.to_json())}
                response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Supplier Found", "data":[]}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def delete(request):
        response = Response()
        s_id = request.data['supplier_id']
        if s_id:
            Suppliers.objects(id=s_id).delete()
            response.data = {"message": "Supplier Deleted Successfully", "data": []}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Please Enter A Valid SupplierID", "data":[]}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    # @api_view(['POST'])
    # def profile_image(request):
    #     response = Response()
    #     path = request.data['avatar']
    #     s_id = request.data['supplier_id']
    #     sup = Suppliers.objects(id=s_id).first()
    #     if sup:
    #         with open(path, 'rb') as image_file:
    #             sup.avatar.put(image_file, content_type = 'image/jpg')
    #         sup.save()
    #         Suppliers.objects(id=s_id).update(__raw__={'$set': {'updated_at': datetime.datetime.now()}})
    #         sup = Suppliers.objects(id=s_id)
    #         response.data = {"message": "Avatar Uploaded Successfully", "data": json.loads(sup.to_json())}
    #         response.status_code = HTTP_200_OK
    #     else:
    #         response.data = {"message": "Something Went Wrong", "data": []}
    #         response.status_code = HTTP_400_BAD_REQUEST
    #     return response
        
# # =============================Shop=============================

class Shop_apis:
    @api_view(['POST'])
    def create(request):
        response = Response()
        nft_collection_id = request.data['nft_collection_id']
        nft_id = request.data['nft_id']
        supplier_id = request.data['supplier_id']
        issued_at = request.data['issued_at']
        profit = request.data['profit']
        extra = request.data['extra']
        contract_expiration = request.data['contract_expiration']
        if request.data:
            new_extra = json.loads(extra)
            payload = dict(nft_collection_id=nft_collection_id, nft_id=nft_id)
            r = requests.post(local_col_ver,data=payload)
            # r = requests.post(example_col_ver,data=payload)
            if r.status_code==200:
                shop = Shop(nft_collection_id=nft_collection_id, 
                                    nft_id=nft_id, supplier_id=supplier_id, updated_at=datetime.datetime.now(), issued_at=issued_at, profit=profit, extra=new_extra, contract_expiration=contract_expiration)
                shop.save()
                response.data = {'message': "Shop Created Successfully For Specified NFT Of Active Collection", 'data': json.loads(shop.to_json())}
                response.status_code = HTTP_201_CREATED
            else:
                response.data = {'message': "NFT Could Not Be Verified!", 'data':[]}
                response.status_code = HTTP_406_NOT_ACCEPTABLE
        else:
            response.data = {"message": "Enter Valid Data", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def edit(request):
        response = Response()
        s_id = request.data['shop_id']
        nft_collection_id = request.data['nft_collection_id']
        nft_id = request.data['nft_id']
        supplier_id = request.data['supplier_id']
        issued_at = request.data['issued_at']
        profit = request.data['profit']
        extra = request.data['extra']
        contract_expiration = request.data['contract_expiration']

        new_extra = json.loads(extra)
        check_update = Shop.objects(id=s_id).update(__raw__={'$set': {'nft_collection_id': nft_collection_id, 'nft_id': nft_id, 'supplier_id': supplier_id, 'issued_at': issued_at
                                                                                                        , 'updated_at': datetime.datetime.now(), 'issued_at':issued_at, 'extra':new_extra, 'profit':profit, 'contract_expiration':contract_expiration}})
        if check_update:
            updated_shop = Shop.objects(id=s_id).first()
            response.data = {'message': "Shop Item Updated Successfully", 'data': json.loads(updated_shop.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Something Went Wrong", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def get(request):
        response = Response()
        s_id = request.data['shop_id']
        find_shop = Shop.objects(id=s_id).first()
        if find_shop:
            response.data = {'message': "Shop Fetched Successfully", 'data': json.loads(find_shop.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Shop Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['GET'])
    def get_all(request):
        response = Response()
        all_item = Shop.objects
        if all_item:
            response.data = {'message': "All Shop Fetched Successfully", 'data': json.loads(all_item.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Shop Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def delete(request):
        response = Response()
        s_id = request.data['shop_id']
        deleted_shop = Shop.objects(id=s_id).delete()
        if deleted_shop:
            response.data = {'message': "Shop Deleted Successfully", 'data': []}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Shop Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def activate(request):
        response = Response()
        s_id = request.data['shop_id']
        state = request.data['activate/deactivate']
        shop = Suppliers.objects(id=s_id)
        if shop:
            if state == "activate":
                Shop.objects(id=s_id).update(__raw__={'$set': {'updated_at': datetime.datetime.now(), 'is_active':True}})
                response.data = {"message": "Shop Activated Successfully", "data": json.loads(shop.to_json())}
                response.status_code = HTTP_200_OK
            if state == "deactivate":
                Shop.objects(id=s_id).update(__raw__={'$set': {'updated_at': datetime.datetime.now(), 'is_active':False}})
                response.data = {"message": "Shop Deactivated Successfully", "data": json.loads(shop.to_json())}
                response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Shop Found", "data":[]}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    # @api_view(['POST'])
    # def upload_image(request):
    #     response = Response()
    #     path = request.data['image']
    #     s_id = request.data['shop_id']
    #     s = Shop.objects(id = s_id).first()
    #     if s:
    #         with open(path, 'rb') as image_file:
    #             item.image.put(image_file, content_type = 'image/jpg')
    #         s.save()
    #         response.data = {"message": "Image Uploaded Successfully", "data": json.loads(s.to_json())}
    #         response.status_code = HTTP_200_OK
    #     else:
    #         response.data = {"message": "Something Went Wrong", "data": []}
    #         response.status_code = HTTP_400_BAD_REQUEST
    #     return response

        
    # @api_view(['POST'])
    # def get_avatar(request):
    #     response = Response()
    #     id = request.data['shop_id']
    #     s = Shop.objects(id=id).first()
    #     if s:
    #         s.image.read()
    #         response.data = {"message": "Fetched Successfully", "data": []}
    #         response.status_code = HTTP_200_OK
    #     else:
    #         response.data = {"message": "Something Went Wrong", "data": []}
    #         response.status_code = HTTP_400_BAD_REQUEST
    #     return response

