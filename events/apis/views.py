


import datetime
import json
from urllib import response
from mongoengine import *
from bson import json_util
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_400_BAD_REQUEST, HTTP_401_UNAUTHORIZED, HTTP_403_FORBIDDEN, HTTP_404_NOT_FOUND, HTTP_406_NOT_ACCEPTABLE
from .models import Events
from django.conf import settings

localhost_col_creator_ver=settings.LOCALHOST_COLLECTION_CREATOR_VERIFY
example_col_creator_ver=settings.EXAMPLE_COLLECTION_CREATOR_VERIFY

class Event_apis:
    @api_view(['POST'])
    def create(request):
        response = Response()
        wallet_address = request.data['wallet_address']
        col_id = request.data['nft_collection_id']
        title = request.data['title']
        issued_at = request.data['issued_at']
        expires_at = request.data['expires_at']
        extra = request.data['extra']
        payload = dict(wallet_address=wallet_address, collection_id=col_id)
        r = requests.post(localhost_col_creator_ver,data=payload)
        # r = requests.post(example_col_creator_ver,data=payload)
        if r.status_code==200:
            event = Events(nft_collection_id=col_id, 
                                    title=title, issued_at=issued_at, updated_at=datetime.datetime.now(), expires_at=expires_at, extra=extra)
            event.save()
            response.data = {'message': "Event Created Successfully", 'data': json.loads(event.to_json())}
            response.status_code = HTTP_201_CREATED
        else:
            response.data = {"message": "Unable To Verify Creator Of Collection", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def edit(request):
        response = Response()
        event_id = request.data['event_id']
        col_id = request.data['nft_collection_id']
        title = request.data['title']
        issued_at = request.data['issued_at']
        updated_at = request.data['updated_at']
        expires_at = request.data['expires_at']
        extra = request.data['extra']
        check_update = Events.objects(id=event_id).update(__raw__={'$set': {'nft_collection_id':col_id, 
                            'title':title, 'nft_collection_id':col_id, 'issued_at':issued_at, 'updated_at':updated_at, 'expires_at':expires_at, 'extra':extra}})
        if check_update:
            updated_event = Events.objects(id=event_id).first()
            response.data = {'message': "Event Updated Successfully", 'data': json.loads(updated_event.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Something Went Wrong", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def get(request):
        response = Response()
        event_id = request.data['event_id']
        find_event = Events.objects(id=event_id).first()
        if find_event:
            response.data = {'message': "Event Fetched Successfully", 'data': json.loads(find_event.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Event Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['GET'])
    def get_all(request):
        response = Response()
        all_event = Events.objects
        if all_event:
            response.data = {'message': "All Events Fetched Successfully", 'data': json.loads(all_event.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Event Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def delete(request):
        response = Response()
        event_id = request.data['event_id']
        deleted_event = Events.objects(id=event_id).delete()
        if deleted_event:
            response.data = {'message': "Event Deleted Successfully", 'data': []}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Event Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def upload_image(request):
        response = Response()
        path = request.data['media']
        event_id = request.data['event_id']
        event = Events.objects(id = event_id).first()
        if event:
            with open(path, 'rb') as image_file:
                event.media.put(image_file, content_type = 'image/jpg')
            event.save()
            response.data = {"message": "Image Uploaded Successfully", "data": json.loads(event.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Something Went Wrong", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

        
    @api_view(['POST'])
    def get_avatar(request):
        response = Response()
        event_id = request.data['event_id']
        event = Events.objects(id=event_id).first()
        if event:
            event.media.read()
            response.data = {"message": "Fetched Successfully", "data": []}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Something Went Wrong", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    # @api_view(['GET'])
    # def trending_events(request):
    #     response = Response()
    #     events = Events.objects

    # @api_view(['POST'])
    # def enter_event(request):
    #     response = Response()
    #     wallet_addr = request.data['wallet_address']
    #     payload = dict(wallet_address=wallet_addr)
    #     if requests.post('http://127.0.0.1:3434/cmd/auth/user/verify/',data=payload)=='HTTP_200_OK':
    #     # if requests.post('https://auth.example.com/cmd/auth/user/verify/',data=payload)=='HTTP_200_OK':

