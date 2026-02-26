import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1- Siteye istek at
url = "http://books.toscrape.com/"
response = requests.get(url)

# 2- HTML'i parse et
soup = BeautifulSoup(response.text, "html.parser")

# 3- Ürünleri bul
products = soup.find_all("article", class_="product_pod")

urun_listesi = []

for product in products:
    # Ürün adı
    name = product.h3.a["title"]
    
    # Fiyat
    price = product.find("p", class_="price_color").text
    
    urun_listesi.append({
        "Ürün Adı": name,
        "Fiyat": price
    })

# 4- DataFrame oluştur
df = pd.DataFrame(urun_listesi)

# 5- Excel'e kaydet
df.to_excel("urunler.xlsx", index=False)

print("Excel dosyası oluşturuldu!")

# Not: Bu kod, "http://books.toscrape.com/" sitesindeki ürünleri çekip bir Excel dosyasına kaydeder.
# requirements: pip install requests beautifulsoup4 pandas openpyxl