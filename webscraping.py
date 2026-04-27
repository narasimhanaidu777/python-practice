import requests
res = requests.get("http://www.example.com")
print(res.text)

import bs4
soup = bs4.BeautifulSoup(res.text, 'lxml')
print(soup.text)

print(soup.select('p'))

title = soup.select('title')
print(title[0].getText())
