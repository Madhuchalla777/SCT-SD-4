import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "http://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

products = soup.find_all("article", class_="product_pod")

data = []

for product in products:
    name = product.h3.a["title"]
    price = product.find("p", class_="price_color").text
    rating = product.p["class"][1]

    data.append([name, price, rating])

df = pd.DataFrame(data, columns=["Name", "Price", "Rating"])
df.to_csv("products.csv", index=False)

print("Data saved to products.csv")