from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Launch browser
driver = webdriver.Chrome()
driver.maximize_window()

# Open URL
driver.get("https://testpages.eviltester.com/pages/forms/html-form/")
time.sleep(2)

# Scroll down
driver.execute_script("window.scrollTo(0,300)")
time.sleep(2)

# Username
driver.find_element(By.NAME, "username").send_keys("Raju kumar")
time.sleep(2)

# Password
driver.find_element(By.NAME, "password").send_keys("95152")
time.sleep(2)

# Comments
driver.find_element(By.NAME, "comments").send_keys(
    "Selenium is used to automate the process of entering username and password."
)
time.sleep(2)

# File upload (give full file path)
driver.find_element(By.NAME, "filename").send_keys(
    r"C:\Users\dell\Pictures\Screenshots\test.png"
)
time.sleep(2)

# Checkboxes
driver.find_element(By.XPATH, "//input[@value='cb1']").click()
time.sleep(1)
driver.find_element(By.XPATH, "//input[@value='cb3']").click()
time.sleep(2)

# Radio button
driver.find_element(By.XPATH, "//input[@value='rd3']").click()
time.sleep(2)

# Multiple select options
driver.find_element(By.XPATH, "//option[@value='ms1']").click()
driver.find_element(By.XPATH, "//option[@value='ms3']").click()
time.sleep(2)

# Drop-down select
dropdown = Select(driver.find_element(By.NAME, "dropdown"))
dropdown.select_by_value("dd4")
time.sleep(2)

# Submit form
driver.find_element(By.XPATH, "//input[@type='submit']").click()
time.sleep(5)

# Close browser
driver.quit()