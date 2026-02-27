from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Initialize the driver (Selenium Manager handles the driver automatically)
driver = webdriver.Chrome()

try:
    # Open a website
    driver.get("https://www.google.com")
    
    # Print the title to console
    print(f"Page title is: {driver.title}")

finally:
    # Close the browser
    driver.quit()