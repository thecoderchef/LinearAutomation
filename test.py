import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
driver.maximize_window()
driver.find_element(By.ID, "user-name" ).send_keys("standard_user")

driver.find_element(By.ID, "password").send_keys("secret_sauce")
time.sleep(5)

driver.find_element(By.ID, "login-button").click()


time.sleep(5)