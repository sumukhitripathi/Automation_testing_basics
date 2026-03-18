from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Start browser
driver = webdriver.Chrome()

# Open website
driver.get("https://www.google.com")

# Find search box
search_box = driver.find_element(By.NAME, "q")

# Search something
search_box.send_keys("AI automation testing")
search_box.send_keys(Keys.RETURN)

time.sleep(3)

# Validate result
assert "AI automation testing" in driver.title

print("Web Test Passed")

driver.quit()