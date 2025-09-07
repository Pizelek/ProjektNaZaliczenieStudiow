from pages.common_page import CommonPage
from locators.cart_locators import CartLocators
from selenium.webdriver.common.by import By


class CartPage(CommonPage):
    def goto_checkout(self):
        self.wait_until_element_visible(By.XPATH, CartLocators.BUTTON_GOTO_CHECKOUT)
        self.find_element(By.XPATH, CartLocators.BUTTON_GOTO_CHECKOUT).click()
