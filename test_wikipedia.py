from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_wikipedia_search():
    driver = webdriver.Chrome()

    driver.get("https://www.wikipedia.org/")

    search = driver.find_element(By.NAME, "search")
    search.send_keys("Python")
    search.send_keys(Keys.RETURN)

    time.sleep(2)

    assert "Python" in driver.title

    driver.quit()