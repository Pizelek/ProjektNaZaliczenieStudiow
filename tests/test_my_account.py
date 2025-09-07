from selenium import webdriver
import pytest

from pages.common_page import CommonPage
from pages.home_page import HomePage
from pages.my_account_page import MyAccountPage
import time


@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.get("https://fakestore.testelka.pl/")
    driver.maximize_window()
    yield driver
    driver.quit()

#Test 1 - Siła hasła zbyt słaba, brak możliwości zarejestrowania nowego użytkownika.

def test_my_account_registration_error_password_strength(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.new_user_registration("94433", 'testuserweakpassword@email.com')

    password_error_string = my_account.fetch_password_error_message()
    print(password_error_string)
    expected_string = 'Słabe - Proszę wpisać mocniejsze hasło.'

    assert expected_string == password_error_string

#Test 2 - Adres e-mail i hasło spełniają warunki utworzenia nowego użytkownika.

def test_my_account_registration_succesful_register(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.new_user_registration("99asd2833a323!41", 'newtestuser01@email.com')

    welcome_string = my_account.fetch_my_account_message()
    print(welcome_string)
    expected_string = 'Witaj newtestuser01 (nie jesteś newtestuser01? Wyloguj się)'
    assert expected_string == welcome_string

#Test 3 - Wprowadzony e-mail już istnieje, brak możliwości zarejestrowania nowego użytkownika.

def test_my_account_registration_error_user_exists(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.new_user_registration("99asd2833a323!41", 'newtestuser01@email.com')

    registration_error_string = my_account.fetch_error_message()
    print(registration_error_string)
    expected_string = 'Błąd: Konto jest już zarejestrowane w newtestuser01@email.com. Zaloguj się lub użyj innego adresu e-mail.'
    assert expected_string == registration_error_string

#Test4 - Założone wcześniej konto skutecznie usunięte.

def test_my_account_delete_account(setup):
    common_page = CommonPage(setup)
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login('99asd2833a323!41', 'newtestuser01@email.com')
    my_account.delete_account()
    common_page.switch_to_default_window()
    homepage.goto_my_account()
    my_account.login('99asd2833a323!41', 'newtestuser01@email.com')
    message = my_account.fetch_error_message()
    expected_string = 'Nieznany adres e-mail. Proszę sprawdzić ponownie lub wypróbować swoją nazwę użytkownika.'
    print(message)
    assert expected_string == message

#Test 5 - Wprowadzony użytkownik nie istnieje, brak możliwości zalogowania się.

def test_my_account_login_error_wrong_user(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a323!41", 'nonexistinguser1')

    login_error_string = my_account.fetch_error_message()
    print(login_error_string)
    expected_string = 'Błąd: brak nonexistinguser1 wśród zarejestrowanych w witrynie użytkowników. Jeśli nie masz pewności co do nazwy użytkownika, użyj adresu e-mail.'
    assert expected_string == login_error_string

#Test 6 - Wprowadzone hasło jest błędne, brak możliwości zalogowania się.

def test_my_account_login_error_wrong_password(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a323!40", 'existinguser1')

    login_error_string = my_account.fetch_error_message()
    print(login_error_string)
    expected_string = 'Błąd: wpisano niepoprawne hasło dla użytkownika existinguser1. Nie pamiętasz hasła?'
    assert expected_string == login_error_string

# Test 7 - Wprowadzone hasło i użytkownik poprawne, logowanie potwierdzone.

def test_my_account_successful_login(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a323!41", 'existinguser1')

    login_string = my_account.fetch_my_account_message()
    print(login_string)
    expected_string = 'Witaj existinguser1 (nie jesteś existinguser1? Wyloguj się)'
    assert expected_string == login_string

#Test 8 - Odzyskanie konta - link do zresetowania hasła wysłany

def test_reset_password(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.reset_password('existinguser1')
    reset_password_string = my_account.fetch_forgot_password_message()
    expected_string = 'Wysłano e-mail do zresetowania hasła.'
    print(reset_password_string)
    assert expected_string == reset_password_string





