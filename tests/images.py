import requests
from bs4 import BeautifulSoup
import re

url = ''
response = requests.get(url)

if response.status_code == 200:
    # Clean up the HTML content
    clean_html = re.sub(r'<script.*?</script>', '', response.text, flags=re.DOTALL)
    soup = BeautifulSoup(clean_html, 'html.parser', from_encoding='utf-8')

    img_tags = soup.find_all('img')
    image_urls = [img['src'] for img in img_tags if 'src' in img.attrs]
    print(image_urls)
else:
    print(f"Failed to fetch images: {response.status_code}")