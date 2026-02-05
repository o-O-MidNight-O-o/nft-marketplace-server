


import datetime
from mongoengine import * 

class owners(EmbeddedDocument):
    owner_walletaddress = StringField()
    royalty = IntField()

class perpetual_royalties(EmbeddedDocument):
    wallet_address = StringField()
    royalty = IntField()

class price_history(EmbeddedDocument):
    owner_walletaddress = StringField()
    sold_at = StringField()
    price = IntField()

class offers(EmbeddedDocument):
    from_walletaddress = StringField()
    expiration = StringField()
    price = IntField()
    
class listings(EmbeddedDocument):
    from_walletaddress = StringField()
    expiration = StringField()
    price = IntField()

class asset_activity(EmbeddedDocument):
    event = StringField()
    expiration = StringField()
    price = IntField()
    receiver_id = StringField()
    from_walletaddress = StringField()
    date = StringField()

# class nft_ids(EmbeddedDocument):
#     nft_id = ObjectIdField()

class NFTs(Document):
    title = StringField(max_length=200)
    description = StringField()
    price = IntField(min_value=0)
    copies = IntField(min_value=1)
    issued_at = StringField()
    expires_at = StringField()
    updated_at = DateTimeField()
    extra = DictField(StringField(), default=dict)
    refrence = DictField(StringField(), default=dict)
    views = IntField(min_value=0)
    likes = IntField(min_value=0)
    current_owner = StringField(min_length=1)                        #WalletAddr
    media = URLField()
    owners = ListField(EmbeddedDocumentField(owners))                                                                                    #[{ "owner_walletaddress": WalletAddr, "royalty": UnsignedInt,}, ... ]
    perpetual_royalties = ListField(EmbeddedDocumentField(perpetual_royalties))                            #[{"user_id": walletAddr, "royalty": UnsignedInt}, ...]
    offers = ListField(EmbeddedDocumentField(offers))                                            #[{"from_walletaddress" : WalletAddr, "expiration": DateTime, "price": UnsignedInt}, ...]  FROM UI
    listings = ListField(EmbeddedDocumentField(listings))                                         #[{"price" : UnsignedInt, "expiration": DateTime, "from_walletaddress": WalletAddr}, ...] FROM UI
    approved_account_ids = DictField(StringField(), default=dict)                                                              #{WalletAddr: UnsignedInt, anotherwalletaddr: int}   walletaddresses which can sell on behalf of owner   FROM UI
    asset_activity = ListField(EmbeddedDocumentField(asset_activity))                            #[{"event" : String, "price": UnsignedInt, "from_wallet_address": WalletAddr, "receiver_id": WalletAddr, "Date": DateTime}, ...] FROM UI
    price_history = ListField(EmbeddedDocumentField(price_history))                                 #[{ "owner_walletaddress" : WalletAddr, "sold_at": DateTime, "price": UnsignedInt}, ...]

class NFT_collections(Document):
    title = StringField(max_length=200, min_length=1, unique=True)
    nft_ids = ListField(StringField())
    category = StringField(min_length=1)
    creator = StringField(min_length=1)              #walletaddr
    floor_price = IntField(min_value=0)
    minted_at = StringField()
    extra = DictField(StringField(), default=dict)
    total_mint_cost = IntField(min_value=0)
    updated_at = DateTimeField()
    description = StringField()
    logo = FileField()
    banner_image = FileField()
    have_shop = BooleanField(default=False)
