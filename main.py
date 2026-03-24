import requests
api_key = "54fb6c69b4f84b1aa1d02d4790b2b389"
url = ("https://newsapi.org/v2/everything?q=india&"
       "from=2026-02-23&sortBy=publishedAt&"
       "apiKey=54fb6c69b4f84b1aa1d02d4790b2b389")

request = requests.get(url)
content = request.json()
for articles in (content["articles"]):
       print(articles["title"])
       print(articles["description"])