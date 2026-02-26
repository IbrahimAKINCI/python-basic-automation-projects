import smtplib
import time
from email.mime.text import MIMEText
import pandas as pd
import os
from dotenv import load_dotenv
from pathlib import Path

# .env yükle
load_dotenv()

EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

BASE_DIR = Path(__file__).parent
file_path = BASE_DIR / "mailler.xlsx"

df = pd.read_excel(file_path)

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(EMAIL, PASSWORD)

for i, row in df.iterrows():

    if str(row.get("durum", "")).strip() == "Gönderildi":
        continue

    to_mail = row["email"]
    isim = row["isim"]

    mesaj = f"""
Merhaba {isim},

Bu mail otomasyon ile gönderilmiştir.
İyi günler.
"""

    msg = MIMEText(mesaj)
    msg["Subject"] = "Otomatik Mail Test"
    msg["From"] = EMAIL
    msg["To"] = to_mail

    try:
        server.sendmail(EMAIL, to_mail, msg.as_string())
        df.at[i, "durum"] = "Gönderildi"
        print(f"{to_mail} adresine gönderildi.")
        time.sleep(2)

    except Exception as e:
        df.at[i, "durum"] = "Hata"
        print(f"{to_mail} gönderilemedi: {e}")

server.quit()

df.to_excel(file_path, index=False)

print("Tüm işlemler tamamlandı.")