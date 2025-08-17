from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
#driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver = webdriver.Chrome()
from Functions import test_login
from Functions import select_item
from Functions import checkout
import time


test_login(driver)
time.sleep(3)

select_item(driver)
time.sleep(3)

checkout(driver)
time.sleep(3)

Successful = driver.find_element(By.CLASS_NAME, "complete-header")
if Successful.is_displayed():
    print("Purchase is successful.")
else:
    print("Purchase is failed.")
    

driver.quit()

