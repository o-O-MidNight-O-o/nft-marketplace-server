


from django.conf import settings
from mongoengine import * 
from django.utils import timezone
import os
import uuid

class Users(Document):
    username = StringField(min_length=1, max_length=200)
    user_id = StringField(max_length=200)
    reg_date = DateTimeField()
    avatar = ImageField(upload_to="")
    last_connect = DateTimeField()
    description = StringField(max_length=300)
    nft_contract_tx_hash = StringField()
