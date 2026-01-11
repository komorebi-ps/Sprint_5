# Задание 1

import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import SignUpLocators, MainPageLocators
from helpers import random_email


class TestSignUpValidValues:

    def test_signup_valid_values(self, browser):
        
        browser.get('https://qa-desk.stand.praktikum-services.ru/')
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(SignUpLocators.LOGIN_SIGNUP_BUTTON))
        
        browser.find_element(*SignUpLocators.LOGIN_SIGNUP_BUTTON).click()
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(SignUpLocators.NO_ACCOUNT_BUTTON))
        
        browser.find_element(*SignUpLocators.NO_ACCOUNT_BUTTON).click()
       
        email = random_email()
        browser.find_element(*SignUpLocators.SIGNUP_EMAIL_INPUT).send_keys(email)

        password = 'qazwsx123' 
        browser.find_element(*SignUpLocators.PASSWORD_INPUT).send_keys(password)
        browser.find_element(*SignUpLocators.PASSWORD_REPEAT_INPUT).send_keys(password)

        browser.find_element(*SignUpLocators.CREATE_ACCOUNT_BUTTON).click()
        userpic = WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(MainPageLocators.USERPIC))

        assert userpic.is_displayed(), "Аватар пользователя не отображается"
        username_element = browser.find_element(*MainPageLocators.USERNAME)
        username_text = username_element.text
        assert "User" in username_text, \
            f"Ожидалось 'User' в имени, получено: '{username_text}'"
