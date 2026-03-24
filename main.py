import requests
from send_email import send_email
api_key = "54fb6c69b4f84b1aa1d02d4790b2b389"
url = ("https://newsapi.org/v2/everything?q=india&"
       "from=2026-02-23&sortBy=publishedAt&"
       "apiKey=54fb6c69b4f84b1aa1d02d4790b2b389")

request = requests.get(url)
content = request.json()
body = ""
for article in (content["articles"]):
       if article["description"] is not None:
              body = body + article["title"] + article["description"] +  2*"\n"

body = body.encode("utf-8")
send_email(message=body)
