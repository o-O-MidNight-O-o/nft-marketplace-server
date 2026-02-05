


from mongoengine import * 

class Events(Document):
    nft_collection_id = StringField(min_length=1)
    title = StringField(min_length=1)
    updated_at = DateTimeField()
    issued_at = DateTimeField()
    expires_at = DateTimeField()
    media = FileField()
    extra = DictField()
    participant = IntField()