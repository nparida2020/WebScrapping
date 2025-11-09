# pip install requests-html
import requests_html
from requests_html import HTMLSession
import pandas as pd



html_session = HTMLSession()
url = 'https://github.com/nparida2020?tab=repositories'
response = html_session.get(url)

container_data = response.html.find('#user-repositories-list',first=True)
# #user-repositories-list represents id of <div> tag

list_data = container_data.find('li')


name = [] # for storing name of repository
lang = [] # language used in code
date = [] # date updated

for item in list_data:    
    data = item.text.split('\n')
    name.append(data[0])
    lang.append(data[1])
    date.append(data[2])

df = pd.DataFrame({'Name':name,'language':lang,'date':date})
df.to_csv('my_repository.csv')