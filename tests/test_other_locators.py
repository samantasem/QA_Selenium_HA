from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demowebshop.tricentis.com/")

# 10 examples: By.CLASS_NAME
print("BY.CLASS_NAME")
print(len(driver.find_elements(By.CLASS_NAME, "search-box-text")))
print(len(driver.find_elements(By.CLASS_NAME, "ui-autocomplete-input")))
print(len(driver.find_elements(By.CLASS_NAME, "search-box-button")))
print(len(driver.find_elements(By.CLASS_NAME, "button-1")))
print(len(driver.find_elements(By.CLASS_NAME, "newsletter-subscribe-button")))
print(len(driver.find_elements(By.CLASS_NAME, "button-2")))
print(len(driver.find_elements(By.CLASS_NAME, "vote-poll-button")))
print(len(driver.find_elements(By.CLASS_NAME, "product-box-add-to-cart-button")))
print(len(driver.find_elements(By.CLASS_NAME, "header-links")))
print(len(driver.find_elements(By.CLASS_NAME, "header-logo")))

# 10 examples: By.ID
print("BY.ID")
print(len(driver.find_elements(By.ID, "small-searchterms")))
print(len(driver.find_elements(By.ID, "newsletter-email")))
print(len(driver.find_elements(By.ID, "newsletter-subscribe-button")))
print(len(driver.find_elements(By.ID, "pollanswers-1")))
print(len(driver.find_elements(By.ID, "pollanswers-2")))
print(len(driver.find_elements(By.ID, "pollanswers-3")))
print(len(driver.find_elements(By.ID, "pollanswers-4")))
print(len(driver.find_elements(By.ID, "vote-poll-1")))
print(len(driver.find_elements(By.ID, "topcartlink")))
print(len(driver.find_elements(By.ID, "flyout-cart")))

# 10 examples: Attribute selectors with CSS_SELECTOR
print("ATTRIBUTE SELECTORS")
print(len(driver.find_elements(By.CSS_SELECTOR, "[type='text']")))
print(len(driver.find_elements(By.CSS_SELECTOR, "[type='submit']")))
print(len(driver.find_elements(By.CSS_SELECTOR, "[type='button']")))
print(len(driver.find_elements(By.CSS_SELECTOR, "[type='radio']")))
print(len(driver.find_elements(By.CSS_SELECTOR, "[name='q']")))
print(len(driver.find_elements(By.CSS_SELECTOR, "[name='NewsletterEmail']")))
print(len(driver.find_elements(By.CSS_SELECTOR, "[value='Search']")))
print(len(driver.find_elements(By.CSS_SELECTOR, "[value='Subscribe']")))
print(len(driver.find_elements(By.CSS_SELECTOR, "[autocomplete='off']")))
print(len(driver.find_elements(By.CSS_SELECTOR, "[id='newsletter-email']")))

# 3 examples: By.NAME
print("BY.NAME")
print(len(driver.find_elements(By.NAME, "q")))
print(len(driver.find_elements(By.NAME, "NewsletterEmail")))
print(len(driver.find_elements(By.NAME, "pollanswers-1")))

# 10 examples: By.XPATH
print("BY.XPATH")
print(len(driver.find_elements(By.XPATH, "//input")))
print(len(driver.find_elements(By.XPATH, "//a")))
print(len(driver.find_elements(By.XPATH, "//div")))
print(len(driver.find_elements(By.XPATH, "//span")))
print(len(driver.find_elements(By.XPATH, "//img")))
print(len(driver.find_elements(By.XPATH, "//input[@type='text']")))
print(len(driver.find_elements(By.XPATH, "//input[@type='radio']")))
print(len(driver.find_elements(By.XPATH, "//input[@name='q']")))
print(len(driver.find_elements(By.XPATH, "//*[@id='newsletter-email']")))
print(len(driver.find_elements(By.XPATH, "//input[contains(@class, 'button')]")))

driver.quit()
