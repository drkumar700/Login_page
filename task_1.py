from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver= webdriver.Chrome()
#driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/login")
#time.sleep()
driver.find_element(By.ID,"username").send_keys("Raju kumar")
driver.find_element(By.ID,"password").send_keys("9515238")
driver.find_element(By.XPATH,'//button[@class="radius"]').click()
time.sleep(5)


'''
url="https://jsonplaceholder.typicode.com/albums"
import requests
response = requests.get(url)
assert response.status_code == 200, f"\nExpected status code 200 but got {response.status_code}"
data = response.json()
assert isinstance(data, list), "\nExpected data to be a list"
data = response.json()
print("\nAPI call successful and data is a list:", data)
print("\nAPI call successful and data is a list\n")'''