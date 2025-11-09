from bs4 import BeautifulSoup
from selenium  import webdriver
import pandas as pd
import requests

products=[] #List to store name of the product
prices=[] #List to store price of the product
#driver = webdriver.Chrome('/usr/lib/chromium-browser/chromedriver')
driver = webdriver.Chrome()
base_url = 'https://www.flipkart.com/search?q=Laptops&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=off&as=off&as-pos=1&as-type=HISTORY&as-backfill=on&page='

page_no = 1
max_page = 5

while page_no <= max_page:
    url = f"{base_url}{page_no}"


    driver.get(url)
    soup = BeautifulSoup(driver.page_source,features="lxml")

    #print(soup)
    for a in soup.findAll(attrs={'class':'tUxRFH'}):
        name=a.find('div', attrs={'class':'_6NESgJ'})
        price=a.find('div', attrs={'class':'Nx9bqj _4b5DiR'})
        products.append(name.text)
        prices.append(price.text)
    print(products)
    print(prices)
    page_no += 1

df = pd.DataFrame({'Product Name':products,'Price':prices})
df.head(10)
df.to_csv('products.csv', index=False, encoding='utf-8')