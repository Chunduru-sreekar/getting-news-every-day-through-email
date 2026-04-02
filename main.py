import requests
from send_email import send_email

topic = "india"

api_key = "54fb6c69b4f84b1aa1d02d4790b2b389"
url = ("https://newsapi.org/v2/everything?"
       f"q={topic}"
       "from=2026-03-02&"
       "sortBy=publishedAt&"
       "apiKey=54fb6c69b4f84b1aa1d02d4790b2b389&"
       "language=en")

request = requests.get(url)
content = request.json()
body = ""
for article in content["articles"][:20]:
       if article["description"] is not  None:
              body = ( body + article["title"]
                       + "\n" + article["description"]
                       + "\n" + article["url"] + 2*"\n")


sender_email = "srikarch285@gmail.com"
receiver_email = "sreekarseshasaichunduru@gmail.com"

message = f"subject: Today's news\nFrom:{sender_email}\nTo:{receiver_email}\n\n{body}"
encoded_message = message.encode("utf-8")
send_email(encoded_message)
