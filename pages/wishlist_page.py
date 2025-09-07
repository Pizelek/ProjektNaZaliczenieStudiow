from pages.common_page import CommonPage
from locators.wishlist_locators import WishlistLocators
from selenium.webdriver.common.by import By


class WishlistPage(CommonPage):
    def add_to_cart(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, WishlistLocators.WISHLIST_ITEM_ADD_TO_CART)
        self.find_element(By.CSS_SELECTOR, WishlistLocators.WISHLIST_ITEM_ADD_TO_CART).click()

    def fetch_wishlist_items(self):
        self.wait_until_element_visible(By.XPATH, WishlistLocators.WISHLIST_ITEM)
        return self.find_elements(By.XPATH, WishlistLocators.WISHLIST_ITEM)
