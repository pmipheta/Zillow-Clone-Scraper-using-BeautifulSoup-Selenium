
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from time import sleep, time
chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach",True)

driver =  webdriver.Chrome(options=chrome_option)
driver.get("https://ozh.github.io/cookieclicker/")
sleep(3)
try:
    
    language_button = driver.find_element(by=By.ID, value="langSelect-EN")
    print("Found language button, clicking...")
    language_button.click()
    sleep(3) 
except NoSuchElementException:
    print("Language selection not found")
sleep(2)

cookie = driver.find_element(By.ID,value="bigCookie")
wait_time = 5

timeout = time() + 5
five_min = time() + 60 * 5  

while True:
    cookie.click()
    if time() > timeout:
        try:
            cookies_element = driver.find_element(By.ID,value="cookies")
            text_cookies = cookies_element.text
            count_cookies = int(text_cookies.split()[0].replace(",",""))
            print(count_cookies)

            products = driver.find_elements(by=By.CSS_SELECTOR, value="div[id^='product']")

            item = None

            for i in reversed(products):
                classes = i.get_attribute("class")
                
                if "enabled" in classes:
                    item = i
                    break

            if item:
                item.click()
                print(f"Bought item: {item.get_attribute('id')}")

        except (NoSuchElementException, ValueError):
            print("click got  it first in web ")

        timeout = time() + wait_time
            

    if time() > five_min:
        try:
            cookies_element = driver.find_element(by=By.ID, value="cookies")
            print(f"Final result: {cookies_element.text}")
        except NoSuchElementException:
            print("Couldn't get final cookie count")
        break