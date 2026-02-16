from flask import Flask
import requests
from bs4 import BeautifulSoup
import pandas as pd

app = Flask(__name__)

@app.route("/")
def scrape_books():

    base_url = "http://books.toscrape.com/"
    next_page = ""
    data = []

    while True:
        url = base_url + next_page

        r = requests.get(url)
        soup = BeautifulSoup(r.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text
            data.append([title, price])

        next_btn = soup.find("li", class_="next")

        if next_btn:
            next_page = next_btn.a["href"]
        else:
            break

    df = pd.DataFrame(data, columns=["Title", "Price"])
    df.to_csv("books.csv", index=False)

    return f"<h2>Scraping Complete!</h2><p>Total Books Scraped: {len(data)}</p>"

if __name__ == "__main__":
    app.run()
