# Задание 7

import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import (
    LoginLocators, 
    SignUpLocators, 
    CreateAdLocators, 
    MainPageLocators, 
    ProfileLocators
)


class TestCreateAd:

    def test_create_ad(self, browser):

        #авторизация
        browser.get('https://qa-desk.stand.praktikum-services.ru/')
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(SignUpLocators.LOGIN_SIGNUP_BUTTON))
        browser.find_element(*SignUpLocators.LOGIN_SIGNUP_BUTTON).click()
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(SignUpLocators.NO_ACCOUNT_BUTTON))
        browser.find_element(*LoginLocators.LOGIN_EMAIL_INPUT).send_keys('paulina321@ya.ru')   
        browser.find_element(*LoginLocators.LOGIN_PASSWORD_INPUT).send_keys('qazwsx123')
        browser.find_element(*LoginLocators.LOGIN_BUTTON).click()
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(MainPageLocators.USERPIC))        

        #создание объявления
        browser.find_element(*CreateAdLocators.CREATE_AD_BUTTON).click()
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(CreateAdLocators.SUBMIT_BUTTON))
        
        browser.find_element(*CreateAdLocators.NAME_INPUT).send_keys('Новое объявление тест')
        browser.find_element(*CreateAdLocators.DESCRIPTION_INPUT).send_keys('Описание объявления')
        browser.find_element(*CreateAdLocators.PRICE_INPUT).send_keys('1234')
        
        browser.find_element(*CreateAdLocators.DROPDOWN_CATEGORY).click()
        WebDriverWait(browser, 5).until(expected_conditions.visibility_of_element_located(CreateAdLocators.CATEGORY_BOOKS))
        browser.find_element(*CreateAdLocators.CATEGORY_BOOKS).click()
       
        browser.find_element(*CreateAdLocators.DROPDOWN_CITY).click()
        WebDriverWait(browser, 5).until(expected_conditions.visibility_of_element_located(CreateAdLocators.CITY_NOVOSIBIRSK))
        browser.find_element(*CreateAdLocators.CITY_NOVOSIBIRSK).click()

        browser.find_element(*CreateAdLocators.RADIOBUTTON_CONDITION_USED).click()

        browser.find_element(*CreateAdLocators.SUBMIT_BUTTON).click()
        WebDriverWait(browser, 5).until(expected_conditions.visibility_of_element_located(MainPageLocators.SEARCH_PLACEHOLDER))

        browser.find_element(*MainPageLocators.USERPIC).click()
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located(ProfileLocators.MY_ADS))
        
        assert browser.find_element(*CreateAdLocators.NAME_OF_LAST_CARD_MY_ADS) == 'Новое объявление тест'
        assert browser.find_element(*CreateAdLocators.PRICE_OF_LAST_CARD_MY_ADS) == '1234'