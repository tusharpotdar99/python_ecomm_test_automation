import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


def test_valid_login(driver):
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/login")

    # Enter valid credentials and submit
    wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys("tomsmith")
    wait.until(EC.visibility_of_element_located((By.ID, "password"))).send_keys("SuperSecretPassword!")
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()

    # Verify login success
    flash_message = wait.until(EC.visibility_of_element_located((By.ID, "flash"))).text
    assert "You logged into a secure area!" in flash_message
    assert "/secure" in driver.current_url


def test_invalid_login(driver):
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/login")

    # Enter invalid credentials and submit
    wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys("wronguser")
    wait.until(EC.visibility_of_element_located((By.ID, "password"))).send_keys("wrongpass")
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()

    # Verify error message
    flash_message = wait.until(EC.visibility_of_element_located((By.ID, "flash"))).text
    assert "Your username is invalid!" in flash_message