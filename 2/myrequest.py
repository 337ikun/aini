import sys
import requests

def get(url):
    try:
        r=requests.get(url)
        r.raise_for_status()
        r.encoding=r.apparent_encoding
        return r
    except Exception:
        print(sys.exc_info()[0:2])