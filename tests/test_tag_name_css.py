from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demowebshop.tricentis.com/")

#tags = ["input", "button", "a", "div", "span", "img", "form", "label", "ul", "li"]

#for tag in tags:
 #   elements = driver.find_elements(By.TAG_NAME, tag)
  #  print(f"Tag: {tag} | Anzahl:{len(elements)}")
#------------- 10 examples: By.TAG_NAME-----------------
print("BY.TAG_NAME")
print(len(driver.find_elements(By.TAG_NAME, "input")))
print(len(driver.find_elements(By.TAG_NAME, "a")))
print(len(driver.find_elements(By.TAG_NAME, "div")))
print(len(driver.find_elements(By.TAG_NAME, "span")))
print(len(driver.find_elements(By.TAG_NAME, "img")))
print(len(driver.find_elements(By.TAG_NAME, "form")))
print(len(driver.find_elements(By.TAG_NAME, "label")))
print(len(driver.find_elements(By.TAG_NAME, "ul")))
print(len(driver.find_elements(By.TAG_NAME, "li")))
print(len(driver.find_elements(By.TAG_NAME, "h2")))


#----------------- 10 examples: By.CSS_SELECTOR------------
print("BY.CSS_SELECTOR")
print(len(driver.find_elements(By.CSS_SELECTOR, "input")))
print(len(driver.find_elements(By.CSS_SELECTOR, "a")))
print(len(driver.find_elements(By.CSS_SELECTOR, "div")))
print(len(driver.find_elements(By.CSS_SELECTOR, "span")))
print(len(driver.find_elements(By.CSS_SELECTOR, "img")))
print(len(driver.find_elements(By.CSS_SELECTOR, "form")))
print(len(driver.find_elements(By.CSS_SELECTOR, "label")))
print(len(driver.find_elements(By.CSS_SELECTOR, "ul")))
print(len(driver.find_elements(By.CSS_SELECTOR, "li")))
print(len(driver.find_elements(By.CSS_SELECTOR, "input[type='radio']")))

input("Press Enter to close the browser...")
driver.quit()