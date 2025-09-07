from selenium import webdriver
import pytest

from pages.common_page import CommonPage
from pages.home_page import HomePage
from pages.my_account_page import MyAccountPage
from pages.address_page import AddressPage


@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.get("https://fakestore.testelka.pl/")
    driver.maximize_window()
    yield driver
    driver.quit()

#Test 25 Wszystkie wymagane nieuzupełnione pola wypełnione - poprawne zatwierdzenie zmian
#Na potrzeby retestów przypadków testowych 25-30 bez konieczności zakładania nowych użytkowników,
#na początku każdego testu użytkownik jest usuwany i zakładany na nowo celem wykasowania istniejących danych adresowych.

def test_shipping_address_set_success(setup):
    common_page = CommonPage(setup)
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    address = AddressPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.delete_account()
    common_page.switch_to_default_window()

    homepage.goto_my_account()
    my_account.new_user_registration("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.goto_address_page()
    address.goto_shipping_address()
    address.set_shipping_details('Stefan', 'Testowy', 'Polska', 'Piskorskiej 12/48', '87-100', 'Toruń')

    success_change_string = address.fetch_success_message()
    expected_string = 'Adres został zmieniony.'
    print(success_change_string)
    assert expected_string == success_change_string

#Test 26 Wszystkie wymagane nieuzupełnione pola poza polem "Imię" wypełnione - Należy uzupełnić pole "Imię" ponownie

def test_shipping_address_required_field_no_firstname(setup):
    common_page = CommonPage(setup)
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    address = AddressPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.delete_account()
    common_page.switch_to_default_window()

    homepage.goto_my_account()
    my_account.new_user_registration("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.goto_address_page()
    address.goto_shipping_address()
    address.set_shipping_details('', 'Testowy', 'Polska', 'Piskorskiej 12/48', '87-100', 'Toruń')

    error_string = address.fetch_error_message()
    expected_string = 'Imię jest wymaganym polem.'
    print(error_string)
    assert expected_string == error_string

#Test 27 Wszystkie wymagane nieuzupełnione pola poza polem "Nazwisko" wypełnione - Należy uzupełnić pole "Nazwisko" ponownie

def test_shipping_address_required_field_no_lastname(setup):
    common_page = CommonPage(setup)
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    address = AddressPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.delete_account()
    common_page.switch_to_default_window()

    homepage.goto_my_account()
    my_account.new_user_registration("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.goto_address_page()
    address.goto_shipping_address()
    address.set_shipping_details('Stefan', '', 'Polska', 'Piskorskiej 12/48', '87-100', 'Toruń')

    error_string = address.fetch_error_message()
    expected_string = 'Nazwisko jest wymaganym polem.'
    print(error_string)
    assert expected_string == error_string

#Test 28 Wszystkie wymagane nieuzupełnione pola poza polem "Ulica" wypełnione - Należy uzupełnić pole "Ulica" ponownie

def test_shipping_address_required_field_no_street(setup):
    common_page = CommonPage(setup)
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    address = AddressPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.delete_account()
    common_page.switch_to_default_window()

    homepage.goto_my_account()
    my_account.new_user_registration("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.goto_address_page()
    address.goto_shipping_address()
    address.set_shipping_details('Stefan', 'Testowy', 'Polska', '', '87-100', 'Toruń')

    error_string = address.fetch_error_message()
    expected_string = 'Ulica jest wymaganym polem.'
    print(error_string)
    assert expected_string == error_string

#Test 29 Wszystkie wymagane nieuzupełnione pola poza polem "Kod pocztowy" wypełnione - Należy uzupełnić pole "Kod pocztowy" ponownie

def test_shipping_address_required_field_no_postcode(setup):
    common_page = CommonPage(setup)
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    address = AddressPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.delete_account()
    common_page.switch_to_default_window()

    homepage.goto_my_account()
    my_account.new_user_registration("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.goto_address_page()
    address.goto_shipping_address()
    address.set_shipping_details('Stefan', 'Testowy', 'Polska', 'Piskorskiej 12/48', '', 'Toruń')

    error_string = address.fetch_error_message()
    expected_string = 'Kod pocztowy jest wymaganym polem.'
    print(error_string)
    assert expected_string == error_string

#Test 30 Wszystkie wymagane nieuzupełnione pola poza polem "Miasto" wypełnione - Należy uzupełnić pole "Miasto" ponownie

def test_shipping_address_required_field_no_city(setup):
    common_page = CommonPage(setup)
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    address = AddressPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.delete_account()
    common_page.switch_to_default_window()

    homepage.goto_my_account()
    my_account.new_user_registration("99asd2833a32341", 'shipping_address_01@email.com')
    my_account.goto_address_page()
    address.goto_shipping_address()
    address.set_shipping_details('Stefan', 'Testowy', 'Polska', 'Piskorskiej 12/48', '87-100', '')

    error_string = address.fetch_error_message()
    expected_string = 'Miasto jest wymaganym polem.'
    print(error_string)
    assert expected_string == error_string
