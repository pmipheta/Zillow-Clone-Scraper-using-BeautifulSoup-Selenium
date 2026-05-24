from bs4  import BeautifulSoup
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from time import sleep
import os 

url="https://appbrewery.github.io/Zillow-Clone/"

response = requests.get(url)
hotel_page = response.text
soup = BeautifulSoup(hotel_page,"html.parser")

link_room = []
price_room = []
address_room = []
all_room = soup.select(".StyledPropertyCardDataWrapper a")
all_price = soup.select(".PropertyCardWrapper .PropertyCardWrapper__StyledPriceLine")
all_address = soup.select(".StyledCard-c11n-8-84 address")
for address in all_room:
    link = address['href'].strip()
    print(link)
    link_room.append(link)

for price in all_price:
    raw_price = price.text.strip()
    # print(raw_price)
    if "+" in raw_price:
        clean_price = raw_price.split('+')[0]
        print(clean_price)
        price_room.append(clean_price)
    elif "+" not in raw_price:
        clean_price = raw_price.split('/')[0]
        print(clean_price)
        price_room.append(clean_price)
for address in all_address:
    raw_address = address.text
    clean_address = raw_address.strip()
    address_room.append(clean_address)

# https://docs.google.com/forms/d/e/1FAIpQLSdyPhZV0xLJcs7gAYNJ-fLnH-J_tIcoGFWbDNQv7oYsKPYIDQ/viewform?usp=publish-editor

chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach",True)
driver =  webdriver.Chrome(options=chrome_option)
for i in range(len(link_room)):
    driver.get("https://docs.google.com/forms/d/e/1FAIpQLSfB2OJU_siHmktnoN7TwfTxvu8S_MtTXgwnMPWRYsMDs_hTrw/viewform?usp=publish-editor")
    sleep(3)

    place_input = driver.find_elements(By.XPATH,"//input[@type='text']")
    button = driver.find_element(By.XPATH,value="//span[text()='ส่ง']")
    print(len(place_input))
    place_input[0].send_keys(address_room[i])
    place_input[1].send_keys(price_room[i])
    place_input[2].send_keys(link_room[i])
    button.click()
    if i != len(link_room)-1:
        add_more_answer = driver.find_element(By.XPATH,value="//a[text()='ส่งคำตอบเพิ่มอีก']")
        add_more_answer.click()
# print(len(place_input))
