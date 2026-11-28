from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://demowebshop.tricentis.com/")

input("Press Enter to close the browser...")

driver.quit()