# Задание 6

import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import SignUpLocators, CreateAdLocators


class TestCreateAdUnathorized:

    def test_create_ad_unathorized(self, browser):

        browser.get('https://qa-desk.stand.praktikum-services.ru/')  
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(SignUpLocators.LOGIN_SIGNUP_BUTTON))

        browser.find_element(*CreateAdLocators.CREATE_AD_BUTTON).click()
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(CreateAdLocators.AUTHORISATION_NEEDED_MODAL_WINDOW))

        assert browser.find_element(*CreateAdLocators.AUTHORISATION_NEEDED_MODAL_WINDOW).is_displayed()