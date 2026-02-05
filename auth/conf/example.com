server {
    listen 80;
    server_name auth.example.com;

    # For Certbot HTTP-01 challenge (optional but recommended)
    location /.well-known/acme-challenge/ {
        root /var/www/certbot;
    }

    # Redirect everything else to HTTPS
    location / {
        return 301 https://$host$request_uri;
    }
}
