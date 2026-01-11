# Задание 5

import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import SignUpLocators, LoginLocators, LogoutLocators, MainPageLocators

class TestLogout:

    def test_logout(self, browser):

        browser.get('https://qa-desk.stand.praktikum-services.ru/')        
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(SignUpLocators.LOGIN_SIGNUP_BUTTON))

        browser.find_element(*SignUpLocators.LOGIN_SIGNUP_BUTTON).click()
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(SignUpLocators.NO_ACCOUNT_BUTTON))

        browser.find_element(*LoginLocators.LOGIN_EMAIL_INPUT).send_keys('paulina321@ya.ru')   
        browser.find_element(*LoginLocators.LOGIN_PASSWORD_INPUT).send_keys('qazwsx123')
        
        browser.find_element(*LoginLocators.LOGIN_BUTTON).click()
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(MainPageLocators.USERPIC))

        browser.find_element(*LogoutLocators.LOGOUT_BUTTON).click()
        WebDriverWait(browser, 10).until_not(expected_conditions.visibility_of_element_located(MainPageLocators.USERPIC))

        assert browser.find_element(*SignUpLocators.LOGIN_SIGNUP_BUTTON).is_displayed()