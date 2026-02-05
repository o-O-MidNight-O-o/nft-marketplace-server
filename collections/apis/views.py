


import datetime
import json
import re
from urllib import response
from mongoengine import *
from bson import json_util
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_400_BAD_REQUEST, HTTP_401_UNAUTHORIZED, HTTP_403_FORBIDDEN, HTTP_404_NOT_FOUND, HTTP_406_NOT_ACCEPTABLE
from .models import NFTs, NFT_collections
import requests
import bson
from django.conf import settings
from django.conf.urls.static import static

example_user_verify=settings.EXAMPLE_USER_VERIFY
local_user_verify=settings.LOCALHOST_USER_VERIFY

# =============================NFT=============================

class NFT_apis:
    @api_view(['POST'])
    def create(request):
        response = Response()
        print(request.data)
        col_id = request.data['collection_id']
        perpetual_royalties = request.data['perpetual_royalties']
        title = request.data['title']
        description = request.data['description']
        issued_at = request.data['issued_at']
        expires_at = request.data['expires_at']
        extra = request.data['extra']
        price = request.data['price']
        current_owner = request.data['current_owner']
        refrence = request.data['refrence']
        media = request.data['media']
        # owners_info = request.data['owners']
        # asset_activity = request.data['asset_activity']
        # copies = request.data['copies']
        # approved = request.data['approved_account_ids']
        # price_history = request.data['price_history']
        # offers = request.data['offers']
        # listings = request.data['listings']

        col = NFT_collections.objects(id=col_id).get()
        if col:
            if NFTs.objects(title=title):
                response.data = {'message': "NFT With That Name Already Exists", 'data': title}
                response.status_code = HTTP_403_FORBIDDEN
            else:
                new_extra = json.loads(extra)
                new_refrence = json.loads(refrence)
                nft = NFTs(price=price, current_owner=current_owner,
                                    title=title, description=description, issued_at=issued_at, media=media, expires_at=expires_at, updated_at=datetime.datetime.now(), extra=new_extra, refrence=new_refrence)
                nft.save()
                nft.perpetual_royalties.append(perpetual_royalties)
                s_id = str(nft.id)
                col.nft_ids.append(s_id)
                col.save()
                NFT_collections.objects(id=col_id).update(__raw__={'$set': {'updated_at':datetime.datetime.now()}})
                # nft.price_history.append(price_history)
                # nft.owners.append(owners_info)
                # nft.offers.append(offers)
                # nft.listings.append(listings)
                # nft.asset_activity.append(asset_activity)
                response.data = {'message': f"NFT Created Successfully", 'data': json.loads(nft.to_json())}
                response.status_code = HTTP_201_CREATED
        else:
            response.data = {"message": "Collection Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def edit(request):
        response = Response()
        nft_id = request.data['nft_id']
        title = request.data['title']
        description = request.data['description']
        issued_at = request.data['issued_at']
        expires_at = request.data['expires_at']
        extra = request.data['extra']
        price = request.data['price']
        approved = request.data['approved_account_ids']
        perpetual_royalties = request.data['perpetual_royalties']
        refrence = request.data['refrence']
        media = request.data['media']
        new_extra = json.loads(extra)
        new_refrence = json.loads(refrence)
        new_approved_account_ids = json.loads(approved)
        nft = NFTs.objects(id=nft_id).first()
        if nft:
            nft.perpetual_royalties.append(perpetual_royalties)
            check_update = nft.update(__raw__={'$set': {'title': title, 'description': description,
                                'price': price, 'approved_account_ids': new_approved_account_ids, 'issued_at': issued_at, 'media':media,'expires_at': expires_at, 'updated_at': datetime.datetime.now(), 'extra': new_extra, 'refrence': new_refrence}})
        if check_update:
            updated_nft = NFTs.objects(id=nft_id).first()
            response.data = {'message': "NFT Updated Successfully", 'data': json.loads(updated_nft.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "Something Went Wrong", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def get(request):
        response = Response()
        nft_id = request.data['nft_id']
        if NFTs.objects(id=nft_id):
            find_nft = NFTs.objects(id=nft_id).get()
            find_nft_col = NFT_collections.objects(nft_ids=nft_id).get()
            col_title = find_nft_col.title
            col_id = find_nft_col.id
            col_creator = find_nft_col.creator
            d = dict(collection_id=str(col_id), collection_title=col_title, collection_creator=col_creator)
            j = json.loads(find_nft.to_json())
            l = []
            l.append(d)
            l.append(j)
            response.data = {'message': "NFT And Its Collection Fetched Successfully", 'data': l}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "NFT Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['GET'])
    def get_all(request):
        response = Response()
        all_nft = NFTs.objects
        if all_nft:
            response.data = {'message': "All NFT Fetched Successfully", 'data': json.loads(all_nft.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No NFT Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    # @api_view(['POST'])
    # def delete(request):
    #     response = Response()
    #     nft_id = request.data['nft_id']
    #     deleted_nft = NFTs.objects(id=nft_id).delete()
    #     if deleted_nft:
    #         response.data = {'message': "NFT Deleted Successfully", 'data': []}
    #         response.status_code = HTTP_200_OK
    #     else:
    #         response.data = {"message": "NFT Not Found", "data": []}
    #         response.status_code = HTTP_404_NOT_FOUND
    #     return response

    @api_view(['POST'])
    def get_user_nft(request):
        response = Response()
        wallet_address = request.data['wallet_address']
        user_id = request.data['user_id']
        payload = dict(id=user_id, wallet_address=wallet_address)
        r = requests.post(local_user_verify,data=payload)
        # r = requests.post(example_user_verify,data=payload)
        if r.status_code==200:
            nfts = NFTs.objects(current_owner=user_id)
            if nfts:
                response.data = {"message": "Fetched Successfully", "data": json.loads(nfts.to_json())}
                response.status_code = HTTP_200_OK
            else:
                response.data = {"message": "No NFTs Found For This User", "data": []}
                response.status_code = HTTP_404_NOT_FOUND
        else:
            response.data = {"message": "User Not Found", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def get_media(request):
        response = Response()
        nft_id = request.data['nft_id']
        nft = NFTs.objects(id=nft_id).first()
        if nft:
            media = nft.media
            response.data = {"message": "Media Fetched Successfully", "data": media}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "NFT Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    # @api_view(['POST'])
    # def sell_nft(request):
    #     response = Response()
    #     nft_id = request.data['nft_id']
    #     client_w = request.data['client_wallet_address']
    #     client_p = request.data['client_price']
    #     c_id = request.data['client_id']
    #     payload = dict(wallet_address=client_w, id=c_id)
    #     r = requests.post(localhost_user_verify, data=payload)
    #     # r = requests.post(example_user_verify,data=payload)
    #     if r.status_code == 200:
    #         nft = NFTs.objects(id=nft_id).first()
    #         if nft:
    #             if nft.price <= client_p & nft.current_owner != client_w:
    #                 payload = dict(wallet_address=nft.current_owner, price=client_p, nft_id=nft_id)
    #                 r = requests.post(localhost_owner_sell_req, data=payload)

    @api_view(['POST'])
    def offer(request):
        response = Response()
        nft_id = request.data['nft_id']
        offer = request.data['offer']
        if request.data:
            nft = NFTs.objects(id=nft_id).get()
            if nft:
                nft.offers.append(offer)
                nft.save()
                NFTs.objects(id=nft_id).update(__raw__={'$set': {'updated_at':datetime.datetime.now()}})
                response.data = {"message": "Offer Submited Successfully", "data": json.loads(nft.to_json())}
                response.status_code = HTTP_200_OK
            else:
                response.data = {"message": "No NFT Found", "data": []}
                response.status_code = HTTP_404_NOT_FOUND
        else:
            response.data = {"message": "Enter Valid Data", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def get_offer(request):
        response = Response()
        nft_id = request.data['nft_id']
        if request.data:
            nft = NFTs.objects(id=nft_id).get()
            if nft:
                # if len(nft.offers)>0:
                    o = nft.offers
                    response.data = {"message": "Offer Fetched Successfully", "data": o}
                    response.status_code = HTTP_200_OK
                # else:
                #     response.data = {"message": "No Offers For This NFT", "data": []}
                #     response.status_code = HTTP_404_NOT_FOUND
            else:
                response.data = {"message": "No NFT", "data": []}
                response.status_code = HTTP_404_NOT_FOUND
        else:
            response.data = {"message": "Enter Valid Data", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response


# # =============================NFT COLLECTION=============================
class NFT_collection_apis:
    @api_view(['POST'])
    def create(request):
        response = Response()
        print(request.data)
        title = request.data['title']
        description = request.data['description']
        creator = request.data['creator']
        category = request.data['category']
        # extra = request.data['extra']
        total_mint_cost = request.data['total_mint_cost']
        path = request.data['logo']
        path_b = request.data['banner_image']

        # new_extra = json.loads(extra)
        col = NFT_collections(total_mint_cost=total_mint_cost, updated_at=datetime.datetime.now(),
                            title=title, description=description, creator=creator, category=category, extra={})
        col.logo.put(path, file_name=title+'_'+'logo')
        col.banner_image.put(path_b, file_name=title+'_'+'banner')
        col.save()
        if col:
            response.data = {'message': "NFT Collection Created Successfully", 'data': json.loads(col.to_json())}
            response.status_code = HTTP_201_CREATED
        else:
            response.data = {"message": "Something Went Wrong", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def edit(request):
        response = Response()
        col_id = request.data['collection_id']
        title = request.data['title']
        description = request.data['description']
        creator = request.data['creator']
        category = request.data['category']
        minted_at = request.data['minted_at']
        extra = request.data['extra']
        total_mint_cost = request.data['total_mint_cost']
        nfts_prices = []
        col = NFT_collections.objects(id=col_id).first()
        if col.nft_ids:
            for i in col.nft_ids:
                nft = NFTs.objects(id=i).first()
                price = nft.price
                nfts_prices.append(price)
            floor = min(nfts_prices)
            new_extra = json.loads(extra)
            check_update = NFT_collections.objects(id=col_id).update(__raw__={'$set': {'title': title, 'category': category, 'description': description, 'minted_at': minted_at, 
                                    'creator': creator, 'extra':new_extra, 'total_mint_cost': total_mint_cost, 'updated_at':datetime.datetime.now(), 'floor_price': floor}})
            if check_update:
                updated_col = NFT_collections.objects(id=col_id)
                response.data = {'message': "NFT Collection Updated Successfully", 'data': json.loads(updated_col.to_json())}
                response.status_code = HTTP_200_OK
        else:
            new_extra = json.loads(extra)
            check_update = NFT_collections.objects(id=col_id).update(__raw__={'$set': {'title': title, 'category': category, 'description': description, 'minted_at': minted_at, 
                        'creator': creator, 'extra':new_extra, 'total_mint_cost': total_mint_cost, 'updated_at':datetime.datetime.now()}})
            if check_update:
                updated_col = NFT_collections.objects(id=col_id)
                response.data = {'message': "NFT Collection Updated Successfully", 'data': json.loads(updated_col.to_json())}
                response.status_code = HTTP_200_OK
            else:
                response.data = {"message": "Something Went Wrong", "data": []}
                response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def get(request):
        response = Response()
        col_id = request.data['collection_id']
        find_col = NFT_collections.objects(id=col_id).first()
        if find_col:
            response.data = {'message': "NFT Collection Fetched Successfully", 'data': json.loads(find_col.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "NFT Collection Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['GET'])
    def get_all(request):
        response = Response()
        all_col = NFT_collections.objects
        if all_col:
            response.data = {'message': "All NFT Collection Fetched Successfully", 'data': json.loads(all_col.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No NFT Collection Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response
        
    @api_view(['POST'])
    def get_logo(request):
        response = Response()
        col_id = request.data['collection_id']
        col = NFT_collections.objects(id=col_id).first()
        if col:
            col.logo.read()
            response.data = {"message": "Fetched Successfully", "data": []}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "NFT Collection Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response
        
    @api_view(['POST'])
    def get_banner(request):
        response = Response()
        col_id = request.data['collection_id']
        col = NFT_collections.objects(id=col_id).first()
        if col:
            col.banner_image.read()
            response.data = {"message": "Fetched Successfully", "data": []}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "NFT Collection Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def get_collection_nfts(request):
        response = Response()
        col_id = request.data['collection_id']
        col = NFT_collections.objects(id=col_id).first()
        if col:
            nfts = []
            for i in col.nft_ids:
                nft = NFTs.objects(id=i)
                serialized = json.loads(nft.to_json())
                nfts.append(serialized)
            response.data = {"message": "Fetched Successfully", "data": nfts}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Collections Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def collection_mint(request):
        response = Response()
        col_id = request.data['collection_id']
        if NFT_collections.objects(id=col_id):
            NFT_collections.objects(id=col_id).update(__raw__={'$set': {'minted_at': datetime.datetime.now(), 'updated_at': datetime.datetime.now()}})
            col = NFT_collections.objects(id=col_id).first()
            response.data = {"message": "Minted Successfully", "data": json.loads(col.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "NFT Collection Not Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def load_collection(request):
        response = Response()
        from_off = request.data['from']
        to_off = request.data['to']
        cols = NFT_collections.objects[int(from_off):int(to_off)]
        if cols:
            response.data = {"message": "Fetched Successfully", "data": json.loads(cols.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Collections Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def verify_collection_creator(request):
        response = Response()
        col_id = request.data['collection_id']
        wallet_addr = request.data['wallet_address']
        col = NFT_collections.objects(id=col_id).first()
        if col:
            if col.creator == wallet_addr:
                response.data = {"message": "Verified Successfully", "data": json.loads(col.to_json())}
                response.status_code = HTTP_200_OK
            else:
                response.data = {"message": "Creator Is Not Valid", "data": []}
                response.status_code = HTTP_406_NOT_ACCEPTABLE
        else:
            response.data = {"message": "No Collections Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def load_price(request):
        response = Response()
        min_p = int(request.data['min'])
        max_p = int(request.data['max'])
        col_id = request.data['collection_id']
        col = NFT_collections.objects(id=col_id).first()
        if col:
            nfts = []
            for i in col.nft_ids:
                nft = NFTs.objects(id=i).first()
                if min_p <= nft.price <= max_p:
                    serialized = json.loads(nft.to_json())
                    nfts.append(serialized)
            response.data = {"message": "Fetched Successfully", "data": nfts}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Collections Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response
                
    @api_view(['POST'])
    def load_by_category(request):
        response = Response()
        cat = request.data['category']
        cols = NFT_collections.objects(category=cat)
        if cols:
            response.data = {"message": "Fetched Successfully", "data": json.loads(cols.to_json())}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Collections Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['GET'])
    def sort_by_category(request):
        response = Response()
        categories = NFT_collections.objects.values_list('category')
        categ = []
        if categories:
            for cat in categories:
                if cat not in categ:
                    categ.append(cat)
            response.data = {"message": "Fetched Successfully", "data": categ}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Categories Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def traded(request):
        response = Response()
        col_id = request.data['collection_id']
        col = NFT_collections.objects(id=col_id).first()
        count = []
        if col:
            for i in col.nft_ids:
                owner_c = NFTs.objects(id=i).values_list('owners').count()
                count.append(owner_c)
            traded = sum(count)
            response.data = {"message": "Calculated Successfully", "data": traded}
            response.status_code = HTTP_200_OK
        else:
            response.data = {"message": "No Trades Found", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def user_col(request):
        response = Response()
        print(request.data)
        user_id = request.data['user_id']
        wallet_address = request.data['wallet_address']
        payload = dict(id=user_id, wallet_address=wallet_address)
        r = requests.post(local_user_verify,data=payload)
        # r = requests.post(example_user_verify,data=payload)
        if r.status_code==200:
            col = NFT_collections.objects(creator=wallet_address).all().values_list('id','title')
            if col:
                response.data = {"message": "Fetched Successfully", "data": json.loads(col.to_json())}
                response.status_code = HTTP_200_OK
            else:
                response.data = {"message": "No Collection Found", "data": []}
                response.status_code = HTTP_404_NOT_FOUND
        else:
            response.data = {"message": "User Not Verfied", "data": []}
            response.status_code = HTTP_404_NOT_FOUND
        return response

    @api_view(['POST'])
    def verify_nft_col_activition(request):
        response = Response()
        nft_id = request.data['nft_id']
        nft_collection_id = request.data['nft_collection_id']
        if request.data:
            col = NFT_collections.objects(id=nft_collection_id, nft_ids=nft_id, have_shop=True)
            print(col)
            if col:
                response.data = {"message": "Collection Verified Successfully", "data": []}
                response.status_code = HTTP_200_OK
            else:
                response.data = {"message": "Collection Is Not Activated For Shop", "data": []}
                response.status_code = HTTP_403_FORBIDDEN
        else:
            response.data = {"message": "Enter Valid IDs", "data": []}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    @api_view(['POST'])
    def activate(request):
        response = Response()
        c_id = request.data['collection_id']
        state = request.data['activate/deactivate']
        if request.data:
            col = NFT_collections.objects(id=c_id)
            if col:
                if state == "activate":
                    NFT_collections.objects(id=c_id).update(__raw__={'$set': {'updated_at': datetime.datetime.now(), 'have_shop':True}})
                    response.data = {"message": "Shop Activated Successfully", "data": json.loads(col.to_json())}
                    response.status_code = HTTP_200_OK
                if state == "deactivate":
                    NFT_collections.objects(id=c_id).update(__raw__={'$set': {'updated_at': datetime.datetime.now(), 'have_shop':False}})
                    response.data = {"message": "Shop Deactivated Successfully", "data": json.loads(col.to_json())}
                    response.status_code = HTTP_200_OK
            else:
                response.data = {"message": "No Collection Found", "data":[]}
                response.status_code = HTTP_404_NOT_FOUND
        else:
            response.data = {"message": "Enter Valid Data", "data":[]}
            response.status_code = HTTP_400_BAD_REQUEST
        return response

    # @api_view(['POST'])
    # def delete(request):
    #     response = Response()
    #     col_id = request.data['collection_id']
    #     deleted_col = NFT_collections.objects(id=col_id).delete()
    #     if deleted_col:
    #         response.data = {'message': "NFT Collection Deleted Successfully", 'data': []}
    #         response.status_code = HTTP_200_OK
    #     else:
    #         response.data = {"message": "NFT Collection Not Found", "data": []}
    #         response.status_code = HTTP_404_NOT_FOUND
    #     return response

    # @api_view(['POSt'])
    # def floor_price(request):
    #     response = Response()
    #     col_id = request.data['collection_id']
    #     col = NFT_collections.objects(id=col_id).first()
    #     if col:
    #         nfts_prices = []
    #         for i in col.nft_ids:
    #             nft = NFTs.objects(id=i).first()
    #             price = nft.price
    #             nfts_prices.append(price)
    #         floor = min(nfts_prices)
    #         response.data = {"message": "Calculated Successfully", "data": floor}
    #         response.status_code = HTTP_200_OK
    #     else:
    #         response.data = {"message": "No Price Found", "data": []}
    #         response.status_code = HTTP_404_NOT_FOUND
    #     return response

# # # =============================NFT Owner=============================
# class NFT_Owner_apis:
#     @api_view(['POST'])
#     def create(request):
#         response = Response()
#         owner_id = request.data['owner_id']
#         nft_id = request.data['nft_id']
#         owned_date = request.data['owned_date']
#         if owner_id & nft_id & owned_date:
#             owner = NFT_owners(owner_id=owner_id, 
#                                 nft_id=nft_id, owned_date=owned_date)
#             # NOTE:
#             # Validate nft id from nft model
#             owner.save()
#             if owner:
#                 response.data = {'message': "NFT Owner Created Successfully", 'data': json.loads(owner.to_json())}
#                 response.status_code = HTTP_201_CREATED
#             else:
#                 response.data = {"message": "Something Went Wrong", "data": []}
#                 response.status_code = HTTP_400_BAD_REQUEST
#         else:
#                 response.data = {"message": "Enter the values", "data": []}
#                 response.status_code = HTTP_400_BAD_REQUEST
#         return response

#     @api_view(['POST'])
#     def edit(request):
#         response = Response()
#         o_id = request.data['id']
#         owner_id = request.data['owner_id']
#         nft_id = request.data['nft_id']
#         owned_date = request.data['owned_date']
#         check_update = NFT_owners.objects(id=o_id).update(__raw__={'$set': {'owner_id': owner_id, 'nft_id': nft_id, 'owned_date': owned_date}})
#         if check_update:
#             updated_o = NFT_owners.objects(id=o_id)
#             response.data = {'message': "NFT Owner Updated Successfully", 'data': json.loads(updated_o.to_json())}
#             response.status_code = HTTP_200_OK
#         else:
#             response.data = {"message": "Something Went Wrong", "data": []}
#             response.status_code = HTTP_400_BAD_REQUEST
#         return response

#     @api_view(['POST'])
#     def get(request):
#         response = Response()
#         o_id = request.data['id']
#         find_o = NFT_owners.objects(id=o_id)
#         if find_o:
#             response.data = {'message': "NFT Owner Fetched Successfully", 'data': json.loads(find_o.to_json())}
#             response.status_code = HTTP_200_OK
#         else:
#             response.data = {"message": "NFT Owner Not Found", "data": []}
#             response.status_code = HTTP_404_NOT_FOUND
#         return response

#     @api_view(['GET'])
#     def get_all(request):
#         response = Response()
#         all_o = NFT_owners.objects
#         if all_o:
#             response.data = {'message': "All NFT Owners Fetched Successfully", 'data': json.loads(all_o.to_json())}
#             response.status_code = HTTP_200_OK
#         else:
#             response.data = {"message": "No NFT Owner Found", "data": []}
#             response.status_code = HTTP_404_NOT_FOUND
#         return response

#     @api_view(['POST'])
#     def delete(request):
#         response = Response()
#         o_id = request.data['id']
#         deleted_o = NFT_owners.objects(id=o_id).delete()
#         if deleted_o:
#             response.data = {'message': "NFT Owner Deleted Successfully", 'data': []}
#             response.status_code = HTTP_200_OK
#         else:
#             response.data = {"message": "NFT Owner Not Found", "data": []}
#             response.status_code = HTTP_404_NOT_FOUND
#         return response