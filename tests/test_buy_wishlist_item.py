from selenium import webdriver
import pytest
from pages.common_page import CommonPage
from pages.home_page import HomePage
from pages.my_account_page import MyAccountPage
from pages.address_page import AddressPage
from pages.store_page import StorePage
from pages.wishlist_page import WishlistPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.order_page import OrderPage
from pages.my_orders_page import MyOrdersPage

@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.get("https://fakestore.testelka.pl/")
    driver.maximize_window()
    yield driver
    driver.quit()

#Test 32 Pełen proces przejścia do potwierdzenia złożenia zamówienia

#Na potrzeby retestów tego przypadków testowych 32-33 bez konieczności zakładania nowych użytkowników,
#na początku każdego testu użytkownik jest usuwany i zakładany na nowo celem wykasowania istniejących zamówień.

def test_add_item_to_wishlist_and_buy_it(setup):
    common_page = CommonPage(setup)
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    address = AddressPage(setup)
    store = StorePage(setup)
    wishlist = WishlistPage(setup)
    cart = CartPage(setup)
    checkout_page = CheckoutPage(setup)
    order = OrderPage(setup)

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login('99asd2833a32341', 'test_buy_from_wishlist_01@email.com')
    my_account.delete_account()
    common_page.switch_to_default_window()
    homepage.goto_my_account()
    my_account.new_user_registration('99asd2833a32341', 'test_buy_from_wishlist_01@email.com')

    my_account.goto_address_page()
    address.goto_billing_address()
    address.set_billing_details('Stefan', 'Testowy', 'Polska', 'Piskorskiej 12/48', '87-100', 'Toruń', '701702703')
    homepage.goto_store()
    store.goto_category_yoga()
    store.goto_item_toskania()
    store.add_to_wishlist()
    homepage.goto_wishlist()
    common_page.switch_to_next_window()
    wishlist.add_to_cart()
    cart.goto_checkout()
    checkout_page.goto_iframe()
    checkout_page.enter_card_number('4242424242424242')
    checkout_page.enter_expiry_date('0527')
    checkout_page.enter_cvc_number('123')
    common_page.switch_to_default_window()
    checkout_page.accept_terms_checkbox()
    checkout_page.place_order()
    order_string = order.fetch_order_confirm_message()
    expected_string = 'Dziękujemy. Otrzymaliśmy Twoje zamówienie.'
    print(order_string)
    assert order_string == expected_string

#Test 33 Sprawdzenie statusu zamówienia po ponownym zalogowaniu się na konto użytkownika oczekującego na zamówienie

def test_check_order_in_my_orders(setup):
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    my_orders = MyOrdersPage(setup)
    placed_orders = 1

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login('99asd2833a32341', 'test_buy_from_wishlist_01@email.com')
    my_account.goto_my_orders_page()
    my_orders_items = my_orders.fetch_my_order_item()
    print('Number of my order items is: ' + str(len(my_orders_items)))
    assert len(my_orders_items) == placed_orders
