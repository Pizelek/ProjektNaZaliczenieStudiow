from selenium import webdriver
import pytest
from pages.common_page import CommonPage
from pages.home_page import HomePage
from pages.my_account_page import MyAccountPage
from pages.store_page import StorePage
from pages.wishlist_page import WishlistPage

@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.get("https://fakestore.testelka.pl/")
    driver.maximize_window()
    yield driver
    driver.quit()

#Test 31 Dodanie dwóch wskazanych produktów do listy życzeń, sprawdzenie czy znajdują się w zakładce "Lista życzeń"
#Na potrzeby retestów tego przypadku bez konieczności zakładania nowych użytkowników,
#na początku każdego testu użytkownik jest usuwany i zakładany na nowo celem wykasowania istniejących produktów z listy życzeń.

def test_add_items_to_wishlist(setup):
    common_page = CommonPage(setup)
    homepage = HomePage(setup)
    my_account = MyAccountPage(setup)
    store = StorePage(setup)
    wishlist = WishlistPage(setup)
    expected_quantity = 0

    homepage.disable_banner()
    homepage.goto_my_account()
    my_account.login("99asd2833a32341", 'test_wishlist_01@email.com')
    my_account.delete_account()
    common_page.switch_to_default_window()
    homepage.goto_my_account()

    my_account.new_user_registration('99asd2833a32341', 'test_wishlist_01@email.com')
    homepage.goto_store()
    store.goto_category_yoga()
    store.goto_item_toskania()
    store.add_to_wishlist()
    expected_quantity += 1
    store.goto_category_yoga()
    store.goto_item_portugaila()
    store.add_to_wishlist()
    expected_quantity += 1
    homepage.goto_wishlist()
    common_page.switch_to_next_window()
    wishlist_items = wishlist.fetch_wishlist_items()
    print('Number of added to wishlist items is: ' + str(len(wishlist_items)))
    assert expected_quantity == len(wishlist_items)
