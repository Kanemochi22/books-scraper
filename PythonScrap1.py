import requests
from bs4 import BeautifulSoup
import gspread
from google.oauth2.service_account import Credentials

# Connexion Google Sheets
scopes = ["https://www.googleapis.com/auth/spreadsheets",
          "https://www.googleapis.com/auth/drive"]
creds = Credentials.from_service_account_file("credentials.json", scopes=scopes)
client = gspread.authorize(creds)
sheet = client.open("Books Scraper").sheet1

# En-têtes
sheet.append_row(["Titre", "Prix"])

base_url = "https://books.toscrape.com/catalogue/page-{}.html"
tous_les_livres = [["Titre", "Prix"]]  # en-tête inclus

for page in range(1, 51):
    response = requests.get(base_url.format(page))
    soup = BeautifulSoup(response.text, "html.parser")
    livres = soup.find_all("article", class_="product_pod")

    for livre in livres:
        titre = livre.h3.a["title"]
        prix = livre.find("p", class_="price_color").text.replace("Â", "")
        tous_les_livres.append([titre, prix])

    print(f"Page {page}/50 récupérée")

# Un seul envoi à la fin
sheet.update(tous_les_livres)
print("Terminé ! 1000 livres dans Google Sheets.")