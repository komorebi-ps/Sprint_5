# Задание 3

import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import SignUpLocators

class TestSignUpExistingUser:

    def test_signup_existing_user(self, browser):

        browser.get('https://qa-desk.stand.praktikum-services.ru/')
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(SignUpLocators.LOGIN_SIGNUP_BUTTON))

        browser.find_element(*SignUpLocators.LOGIN_SIGNUP_BUTTON).click()
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(SignUpLocators.NO_ACCOUNT_BUTTON))      

        browser.find_element(*SignUpLocators.NO_ACCOUNT_BUTTON).click()

        email = 'paulina321@ya.ru'
        browser.find_element(*SignUpLocators.SIGNUP_EMAIL_INPUT).send_keys(email)

        password = 'qazwsx123' 
        browser.find_element(*SignUpLocators.PASSWORD_INPUT).send_keys(password)
        browser.find_element(*SignUpLocators.PASSWORD_REPEAT_INPUT).send_keys(password)

        browser.find_element(*SignUpLocators.CREATE_ACCOUNT_BUTTON).click()

        email_input = browser.find_element(*SignUpLocators.SIGNUP_EMAIL_INPUT_PARENT)
        password_input = browser.find_element(*SignUpLocators.SIGNUP_PASSWORD_INPUT_PARENT)
        repeat_password_input = browser.find_element(*SignUpLocators.SIGNUP_PASSWORD_REPEAT_INPUT_PARENT)
        WebDriverWait(browser, 5).until(expected_conditions.visibility_of_element_located(SignUpLocators.ERROR_TEXT))

        assert browser.find_element(*SignUpLocators.ERROR_TEXT).is_displayed()
        assert "inputError" in email_input.get_attribute("class")
        assert "inputError" in password_input.get_attribute("class")
        assert "inputError" in repeat_password_input.get_attribute("class")


