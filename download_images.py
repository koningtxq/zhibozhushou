import os
import urllib.request
import ssl

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

urls = {
    "assets/images/slide1.jpg": "https://images.unsplash.com/photo-1524178232363-1fb2b075b955?ixlib=rb-1.2.1&auto=format&fit=crop&w=1950&q=80",
    "assets/images/slide2.jpg": "https://images.unsplash.com/photo-1553877615-30c7348540d9?ixlib=rb-1.2.1&auto=format&fit=crop&w=1950&q=80",
    "assets/images/feature1.jpg": "https://images.unsplash.com/photo-1588196749597-9ff075ee6b5b?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80",
    "assets/images/feature2.jpg": "https://images.unsplash.com/photo-1531403009284-440f080d1e12?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80",
    "assets/images/feature3.jpg": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80",
    "assets/images/qrcode.png": "https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=ExampleContact"
}

opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx))
opener.addheaders = [('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')]
urllib.request.install_opener(opener)

for path, url in urls.items():
    try:
        print(f"Downloading {path}...")
        urllib.request.urlretrieve(url, path)
        print("Success.")
    except Exception as e:
        print(f"Failed to download {path}: {e}")
