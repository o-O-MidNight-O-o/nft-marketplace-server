


from django.conf import settings
from mongoengine import * 

class Suppliers(Document):
    first_name = StringField(min_length=1)
    last_name = StringField(min_length=1)
    phone_number = StringField(min_length=1)
    address = StringField(min_length=1)
    joined_at = DateTimeField()
    updated_at = DateTimeField()
    is_active = BooleanField(default=False)
    extra = DictField()
    avatar = FileField()
    document = FileField()

class Shop(Document):
    nft_collection_id = StringField(min_length=1)
    nft_id = StringField(min_length=1)
    supplier_id = StringField(min_length=1)
    profit = IntField(min_value=1)
    issued_at = StringField()
    updated_at = DateTimeField()
    is_active = BooleanField(default=False)
    extra = DictField()
    contract_expiration = StringField(min_length=1)