from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time
driver = webdriver.Chrome() 
driver.get("https://testpages.eviltester.com/pages/forms/html-form/")
driver.maximize_window()
time.sleep(2)
driver.execute_script("window.scrollTo(0,300)")
time.sleep(2)
driver.find_element(By.XPATH, "//input[@name='username']").send_keys("Raju kumar")
time.sleep(2)
driver.find_element(By.XPATH,"//input[@name='password']").send_keys("95152")
time.sleep(2)
driver.find_element(By.XPATH,"//textarea[@name='comments']").send_keys("Selenium is used in a login page to automate the process of entering username and password, clicking")
time.sleep(2)
driver.find_element(By.XPATH,"//input[@name='filename']").send_keys(r"C:\Users\dell\Pictures\Screenshots")
time.sleep(2)

driver.find_element(By.XPATH,"//input[@value='cb1']").click()
time.sleep(2)
driver.find_element(By.XPATH,"//input[@value='cb3']").click()
time.sleep(2)
driver.find_element(By.XPATH,"//input[@value='rd3']").click()
time.sleep(2)
driver.find_element(By.XPATH,"//option[@value='ms1']").click()
time.sleep(2)
driver.find_element(By.XPATH,"//option[@value='ms3']").click()
time.sleep(2)
driver.find_element(By.XPATH,"//option[@value='dd4']").is_selected()
time.sleep(2)
driver.find_element(By.XPATH,'//input[@value="submit"]').click()
time.sleep(5)



