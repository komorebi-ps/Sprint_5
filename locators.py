from selenium.webdriver.common.by import By


class SignUpLocators:
    LOGIN_SIGNUP_BUTTON = (By.XPATH, "//*[text()='Вход и регистрация']")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//*[text()='Нет аккаунта']")
    SIGNUP_EMAIL_INPUT = (By.XPATH, "//input[@name='email']")
    SIGNUP_EMAIL_INPUT_PARENT = (By.XPATH, "//input[@name='email']/..")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//*[text()='Создать аккаунт']")
    SIGNUP_PASSWORD_INPUT = (By.XPATH, "//*[@name='password']")
    SIGNUP_PASSWORD_INPUT_PARENT = (By.XPATH, "//*[@name='password']/..")
    SIGNUP_PASSWORD_REPEAT_INPUT = (By.XPATH, "//*[@name='submitPassword']")
    SIGNUP_PASSWORD_REPEAT_INPUT_PARENT = (By.XPATH, "//*[@name='submitPassword']/..")
    USERPIC = (By.XPATH, "//button[text()='Разместить объявление']/../div/button[@class='circleSmall']")
    USERNAME = (By.XPATH, "//*[@class='profileText name']")
    ERROR_TEXT = (By.XPATH, "//*[@name='email']/../../../span")

class LoginLocators:
    LOGIN_EMAIL_INPUT = (By.XPATH, "//input[@name='email']")
    LOGIN_PASSWORD_INPUT = (By.XPATH, "//*[@name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")

class LogoutLocators:
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выйти']")

class CreateAdLocators:
    CREATE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
    AUTHORISATION_NEEDED_MODAL_WINDOW = (By.XPATH, "//*[@class='popUp_shell__LuyqR']/div/h1[text()='Чтобы разместить объявление, авторизуйтесь']")
    NAME_INPUT = (By.XPATH, "//input[@name='name']")
    DESCRIPTION_INPUT = (By.XPATH, "//input[@name='description']")
    PRICE_INPUT = (By.XPATH, "//input[@name='price']")
    DROPDOWN_CATEGORY = (By.XPATH, "//input[@name='category']/following-sibling::button")
    CATEGORY_BOOKS = (By.XPATH, "//*[text() = 'Книги']")
    DROPDOWN_CITY = (By.XPATH, "//input[@name='city']/following-sibling::button")
    CITY_NOVOSIBIRSK = (By.XPATH, "//*[text() = 'Новосибирск']")
    RADIOBUTTON_CONDITION_USED = (By.XPATH, "//input[@value='Б/У']")
    SUBMIT_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")
    NAME_OF_LAST_CARD_MY_ADS = (By.XPATH, "//div[@class='card'][last()]/descendant::div[@class='about']/h2")
    PRICE_OF_LAST_CARD_MY_ADS = (By.XPATH, "//div[@class='card'][last()]/descendant::div[@class='price']/h2")

class MainPageLocators:
    USERPIC = (By.XPATH, "//button[text()='Разместить объявление']/../div/button[@class='circleSmall']")
    USERNAME = (By.XPATH, "//*[@class='profileText name']")
    SEARCH_PLACEHOLDER = (By.XPATH, "//*[@placeholder='Я хочу купить...']")

class ProfileLocators:
    MY_ADS = (By.XPATH, "//*[text()='Мои объявления']")