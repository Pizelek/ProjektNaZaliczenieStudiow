from selenium import webdriver
import pytest

from pages.common_page import CommonPage
from pages.home_page import HomePage
from pages.my_account_page import MyAccountPage
from pages.account_details_page import AccountDetails



@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.get("https://fakestore.testelka.pl/")
    driver.maximize_window()
    yield driver
    driver.quit()

#Test 9 - Wymagane pola: "Imię" oraz "Nazwisko" puste - brak możliwości zatwierdzenia zmian.
#Na potrzeby retestów przypadków testowych 9-17 bez konieczności zakładania nowych użytkowników,
#na początku testu 9 użytkownik jest usuwany i zakładany na nowo celem wykasowania istniejących danych osobowych.

def test_account_details_no_required_fields(setup):
    common_page = CommonPage(setup)
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    account_details = AccountDetails(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("newpassword23341!", 'account_details_01@email.com')
    my_account.delete_account()
    common_page.switch_to_default_window()

    homepage.goto_my_account()
    my_account.new_user_registration("99asd2833a323!41", 'account_details_01@email.com')
    my_account.goto_account_details_page()
    account_details.save_changes()
    error_string = account_details.fetch_error_message()
    expected_string = 'Imię jest wymaganym polem.\nNazwisko jest wymaganym polem.'
    print(error_string)
    assert expected_string == error_string

#Test 10 - Wymagane pola: "Imię" uzupełnione, "Nazwisko" puste - brak możliwości zatwierdzenia zmian.

def test_account_details_required_field_only_first_name(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    account_details = AccountDetails(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a323!41", 'account_details_01@email.com')
    my_account.goto_account_details_page()
    account_details.set_user_first_name('Marcin')
    account_details.save_changes()
    error_string = account_details.fetch_error_message()
    expected_string = 'Nazwisko jest wymaganym polem.'
    print(error_string)
    assert expected_string == error_string

#Test 11 - Wymagane pola: "Imię" puste, "Nazwisko" uzupełnione - brak możliwości zatwierdzenia zmian.

def test_account_details_required_field_only_last_name(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    account_details = AccountDetails(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a323!41", 'account_details_01@email.com')
    my_account.goto_account_details_page()
    account_details.set_user_last_name('Kowalski')
    account_details.save_changes()
    error_string = account_details.fetch_error_message()
    expected_string = 'Imię jest wymaganym polem.'
    print(error_string)
    assert expected_string == error_string

#Test 12 - Wymagane pola: "Imię" i "Nazwisko" uzupełnione - poprawne zatwierdzenie zmian

def test_account_details_change_first_last_name(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    account_details = AccountDetails(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a323!41", 'account_details_01@email.com')
    my_account.goto_account_details_page()
    account_details.set_user_first_name('Marcin')
    account_details.set_user_last_name('Kowalski')
    account_details.save_changes()
    name_change_string = account_details.fetch_success_message()
    expected_string = 'Zmieniono szczegóły konta.'
    print(name_change_string)
    assert expected_string == name_change_string

#Test 13 Pole "Aktualne hasło" wprowadzone, pola "Nowe hasło" oraz "Potwierdź nowe hasło" puste - brak możliwości zatwierdzenia zmian.

def test_account_details_change_password_only_current(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    account_details = AccountDetails(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a323!41", 'account_details_01@email.com')
    my_account.goto_account_details_page()
    account_details.set_current_password('99asd2833a323!41')
    account_details.save_changes()
    current_password_string = account_details.fetch_error_message()
    expected_string = 'Proszę wypełnić wszystkie pola haseł.'
    print(current_password_string)
    assert expected_string == current_password_string

#Test 14 Pola "Aktualne hasło" oraz "Nowe hasło" wprowadzone, pole "Potwierdź nowe hasło" puste - brak możliwości zatwierdzenia zmian.

def test_account_details_change_password_not_confirmed(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    account_details = AccountDetails(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a323!41", 'account_details_01@email.com')
    my_account.goto_account_details_page()
    account_details.set_current_password('99asd2833a323!41')
    account_details.set_new_password('newpassword23341!')
    account_details.save_changes()
    not_confirmed_string = account_details.fetch_error_message()
    expected_string = 'Proszę ponownie wpisać swoje hasło.'
    print(not_confirmed_string)
    assert  expected_string == not_confirmed_string

#Test 15 Pole "Aktualne hasło" błędnie wprowadzone, pola "Nowe hasło" oraz "Potwierdź nowe hasło" wprowadzone prawidłowo - brak możliwości zatwierdzenia zmian.

def test_account_details_change_password_wrong_current(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    account_details = AccountDetails(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a323!41", 'account_details_01@email.com')
    my_account.goto_account_details_page()
    account_details.set_current_password('wrongpassword')
    account_details.set_new_password('newpassword23341!')
    account_details.confirm_new_password('newpassword23341!')
    account_details.save_changes()
    wrong_current_string = account_details.fetch_error_message()
    expected_string = 'Aktualne hasło jest nieprawidłowe.'
    print(wrong_current_string)
    assert  expected_string == wrong_current_string

#Test 16 Pola "Aktualne hasło" oraz "Nowe hasło" wprowadzone prawidłowo, pole "Potwierdź nowe hasło" różni się od pola "Nowe hasło" - brak możliwości zatwierdzenia zmian.

def test_account_details_change_password_new_different(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    account_details = AccountDetails(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a323!41", 'account_details_01@email.com')
    my_account.goto_account_details_page()
    account_details.set_current_password('99asd2833a323!41')
    account_details.set_new_password('newpassword23341!')
    account_details.confirm_new_password('newpassword23341')
    account_details.save_changes()
    new_different_string = account_details.fetch_error_message()
    expected_string = 'Nowe hasła nie są takie same.'
    print(new_different_string)
    assert  expected_string == new_different_string

#Test 17 Pola "Aktualne hasło", "Nowe hasło" oraz "Potwierdź nowe hasło" wypełnione prawidłowo - zmiana hasła potwierdzona.

def test_account_details_change_password(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    account_details = AccountDetails(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a323!41", 'account_details_01@email.com')
    my_account.goto_account_details_page()
    account_details.set_current_password('99asd2833a323!41')
    account_details.set_new_password('newpassword23341!')
    account_details.confirm_new_password('newpassword23341!')
    account_details.save_changes()
    changed_details_string = account_details.fetch_success_message()
    expected_string = 'Zmieniono szczegóły konta.'
    print(changed_details_string)
    assert  expected_string == changed_details_string

