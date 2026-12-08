"""Selenium tests for the Lab Assignment 3 page (FA23-BSE-064)."""
import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SITE_URL = os.environ.get("SITE_URL", "http://web")
REPORT_DIR = os.environ.get("REPORT_DIR", "reports")
NAME = "Muhammad Asim Virk"
ROLL = "FA23-BSE-064"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.binary_location = os.environ.get("CHROME_BIN", "/usr/bin/chromium")
    for arg in ("--headless=new", "--no-sandbox", "--disable-dev-shm-usage",
                "--window-size=1280,900"):
        options.add_argument(arg)
    service = Service(os.environ.get("CHROMEDRIVER_PATH", "/usr/bin/chromedriver"))
    drv = webdriver.Chrome(service=service, options=options)
    drv.get(SITE_URL)
    yield drv
    drv.quit()


def test_title_contains_roll_number(driver):
    assert ROLL in driver.title


def test_heading_shows_name_and_roll_number(driver):
    heading = driver.find_element(By.ID, "heading")
    assert heading.text == NAME
    assert driver.find_element(By.ID, "roll-number").text == ROLL


def test_button_click_shows_message(driver):
    message = driver.find_element(By.ID, "greet-message")
    assert message.text == ""
    driver.find_element(By.ID, "greet-btn").click()
    WebDriverWait(driver, 5).until(
        EC.text_to_be_present_in_element((By.ID, "greet-message"), "Hello"))
    assert NAME in message.text


def test_text_box_submit_displays_text(driver):
    text = "CI/CD with Jenkins and Selenium"
    box = driver.find_element(By.ID, "text-input")
    box.send_keys(text)
    driver.find_element(By.ID, "submit-btn").click()
    WebDriverWait(driver, 5).until(
        EC.text_to_be_present_in_element((By.ID, "text-output"), text))
    assert driver.find_element(By.ID, "text-output").text == "You entered: " + text

    os.makedirs(REPORT_DIR, exist_ok=True)
    driver.save_screenshot(os.path.join(REPORT_DIR, "text_submit.png"))


def test_empty_submit_shows_hint(driver):
    driver.find_element(By.ID, "submit-btn").click()
    WebDriverWait(driver, 5).until(
        EC.text_to_be_present_in_element((By.ID, "text-output"), "Please"))
    assert driver.find_element(By.ID, "text-output").text == "Please enter some text first."
