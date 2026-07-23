import requests 
from bs4 import BeautifulSoup 
url = "https://quotes.toscrape.com"

try:      
  response = requests.get(url)
  response.raise_for_status()

  soup = BeautifulSoup(response.text, "html.parser")  
  qoutes = soup.find_all("span", class_="text")
  authors = soup.find_all("small", class_="author")

  if not qoutes:
   print("no qoutes found - page structure may have changed")
  else :
      for qoute, author in zip(qoutes, authors):
        print(f"{qoute.text}-{author.text}")

except requests.exceptions.ConnectionError:
       print("connection error")
except requests.exceptions.Timeout:
     print("this request timed out")
except requests.exceptions.RequestException as e:
     print("something went wrong with requests")