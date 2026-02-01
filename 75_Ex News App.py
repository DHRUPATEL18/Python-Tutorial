import requests
import json

query = input("What Type Of News You Like To Read : ")
url = f"https://newsapi.org/v2/everything?q={query}&from=2024-11-28&sortBy=publishedAt&apiKey=6ac24ad8518340d6a540aa974931a553"

r = requests.get(url)
news = json.loads(r.text)

for article in news["articles"]:
    print(article["title"])
    print(article["description"])
    print("-------------------------------")

print("Thank you for visiting")