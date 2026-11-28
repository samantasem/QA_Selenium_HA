from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demowebshop.tricentis.com/")

for element in driver.find_elements(By.TAG_NAME, "input"):
    print("NAME:", element.get_attribute("name"))

driver.quit()