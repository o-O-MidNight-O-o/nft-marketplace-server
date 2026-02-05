


from django.urls import path
from .views import NFT_apis, NFT_collection_apis

urlpatterns = [
    path('nft/create/', NFT_apis.create),
    path('nft/edit/', NFT_apis.edit),
    path('nft/get/', NFT_apis.get),
    path('nft/all/', NFT_apis.get_all),
    path('nft/user/', NFT_apis.get_user_nft), #Verify User By Wallet Address & Return His/Her NFTs
    path('nft/img/', NFT_apis.get_media),
    path('nft/offer/', NFT_apis.offer), #Add Offer To NFT
    path('nft/get/offer/', NFT_apis.get_offer), #Get Offers Of A NFT
    # path('nft/del/', NFT_apis.delete),

    path('col/create/', NFT_collection_apis.create),
    path('col/edit/', NFT_collection_apis.edit),
    path('col/get/', NFT_collection_apis.get),
    path('col/all/', NFT_collection_apis.get_all),
    path('col/get/logo/', NFT_collection_apis.get_logo),
    path('col/get/banner/', NFT_collection_apis.get_banner),
    path('col/nfts/', NFT_collection_apis.get_collection_nfts), #Get Collection's NFTs
    path('col/mint/', NFT_collection_apis.collection_mint), #Mint Collection
    path('col/load/', NFT_collection_apis.load_collection),
    path('col/creator/verify/', NFT_collection_apis.verify_collection_creator), #Verify Creator Of Collection
    path('col/limit/', NFT_collection_apis.load_price), #From min to max price of nfts of a collection
    path('col/load/cat/', NFT_collection_apis.load_by_category), #Loads all collections of a category
    path('col/sort/cat/', NFT_collection_apis.sort_by_category), #Loads all collections of all categories
    path('col/trd/', NFT_collection_apis.traded), #Traded
    path('col/user/', NFT_collection_apis.user_col), #Users collections
    path('col/verify/', NFT_collection_apis.verify_nft_col_activition), #verify if a nft is in a collection and that collection is activated for shop or not
    path('col/active/', NFT_collection_apis.activate), #verify if a nft is in a collection and that collection is activated for shop or not
    # path('col/del/', NFT_collection_apis.delete),
    # path('col/floor/', NFT_collection_apis.floor_price),

    # path('owner/create/', NFT_Owner_apis.create),
    # path('owner/edit/', NFT_Owner_apis.edit),
    # path('owner/get/', NFT_Owner_apis.get),
    # path('owner/all/', NFT_Owner_apis.get_all),
    # path('owner/del/', NFT_Owner_apis.delete),
    ]

