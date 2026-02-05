#!/bin/sh


#sudo apt update
#sudo apt upgrade -y
#sudo apt install python3-Dev
python3 -m venv example_env
source example_env/bin/activate
pip install -r requirements.txt
pm2 start auth/auth.sh --name=nft-marketplace-server-auth
pm2 start collections/collections.sh --name=nft-marketplace-server-collections
pm2 start events/events.sh --name=nft-marketplace-server-events
pm2 start shop/shop.sh --name=nft-marketplace-server-shop