import os
import urllib.request
import ssl

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

urls = {
    # Try cleaning up the URL
    "assets/images/slide1.jpg": "https://images.unsplash.com/photo-1524178232363-1fb2b075b955",
    "assets/images/slide2.jpg": "https://images.unsplash.com/photo-1553877615-30c7348540d9"
}

opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx))
opener.addheaders = [('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')]
urllib.request.install_opener(opener)

for path, url in urls.items():
    try:
        print(f"Downloading {path} from {url}...")
        urllib.request.urlretrieve(url, path)
        print("Success.")
    except Exception as e:
        print(f"Failed to download {path}: {e}")
