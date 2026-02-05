


import base64
import json
import os
from urllib import response
from rest_framework.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_400_BAD_REQUEST, HTTP_401_UNAUTHORIZED, HTTP_403_FORBIDDEN, HTTP_404_NOT_FOUND, HTTP_406_NOT_ACCEPTABLE
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.conf import settings
import datetime
from .models import Users
from bson import json_util
from mongoengine import *
from django.conf import settings
from django.conf.urls.static import static

# ====================================USERS=====================================
class UserApi:
    @api_view(['POST'])
    def login(request):
        response = Response()
        print(request.data)
        wallet_address = request.data['wallet_address']
        if wallet_address:
            user = Users.objects(username = wallet_address).first()
            if user:
                Users.objects(username=wallet_address).update(__raw__={'$set': {'last_connect': datetime.datetime.now()}})
                response.data = {"message": "Logged In Successfully", "data":  json.loads(user.to_json())}
                response.status_code = HTTP_200_OK
            else:
                user = Users(username=wallet_address, user_id=wallet_address, reg_date=datetime.datetime.now(), last_connect=datetime.datetime.now())
                user.save()
                response.data = {"message": "Signed up Successfully", "data": json.loads(user.to_json())}
                response.status_code = HTTP_201_CREATED
        else:
            response.data = {"message": "Please Enter A Valid Wallet Address"}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def edit(request):
        response = Response()
        id = request.data['id']
        description = request.data['description']
        find_user = Users.objects(id = id)
        if find_user:
            Users.objects(id=id).update(__raw__={'$set': {'description': description, 'last_connect': datetime.datetime.now()}})
            updated_user = Users.objects(id=id).first()
            response.data = {"message": "Updated Successfully", "data": json.loads(updated_user.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No User Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response


    @api_view(['POST'])
    def get_user(request):
        response = Response()
        id = request.data['id']
        if Users.objects(id=id):
            find_user = Users.objects(id=id).first()
            response.data = {"message": "User Fetched Successfully", "data": json.loads(find_user.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Such User", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response


    @api_view(['GET'])
    def get_all_users(request):
        response = Response()
        if Users.objects:
            response.data = {"message": "Fetched Successfully", "data": json.loads((Users.objects.to_json()))}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Such User", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response


    @api_view(['POST'])
    def profile_image(request):
        response = Response()
        avatar = request.data['avatar']
        user_id = request.data['user_id']
        if request.data:
            img_extension = os.path.splitext(avatar)[1]
            user = Users.objects(id = user_id).first()
            if user:
                a = open(avatar,'rb')
                data = a.read()
                a.close()
                user_folder = 'auth/'
                if not os.path.exists(user_folder):
                    os.mkdir(user_folder)
                img_save_path = user_folder + 'avatar' + str( user_id) + img_extension
                print(img_save_path)
                with open(img_save_path, 'wb') as f:
                    f.write(data)
                    f.close()
                Users.objects(id=user_id).update(__raw__={'$set': {'last_connect': datetime.datetime.now(), 'avatar': str(img_save_path)}})
                response.data = {"message": "Avatar Uploaded Successfully", "data": str(img_save_path)}
                response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Something Went Wrong", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response


    @api_view(['POST'])
    def get_avatar(request):
        response = Response()
        u_id = request.data['user_id']
        user = Users.objects(id=u_id).first()
        if user:
            # path = user.avatar
            response.data = {"message": "Fetched Successfully", "data": json.loads(user.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Something Went Wrong", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response


    @api_view(['POST'])
    def verify_user(request):
        response = Response()
        u_id = request.data['id']
        wallet_address = request.data['wallet_address']
        if Users.objects(id=u_id,username=wallet_address):
            response.data = {"message": "User Verified", "data": []}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "User Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def is_deployed(request):
        response = Response()
        h = request.data['hash']
        u_id = request.data['user_id']
        if h:
            user = Users.objects(id=u_id).first()
            if user:
                user.update(__raw__={'$set':{'nft_contract_tx_hash':h}})
                response.data = {"message": "Hash Of User Updated Successfully", "data": json.loads(user.to_json())}
                response.status_code = HTTP_200_OK
            else:
                response.data = {"message": "User Not Found", "data": []}
                response.status_code = HTTP_404_NOT_FOUND
        else:
            response.data = {"message": "Enter A Valid Hash", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response