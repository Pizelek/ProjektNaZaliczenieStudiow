from pages.common_page import CommonPage
from locators.order_locators import OrderLocators
from selenium.webdriver.common.by import By


class OrderPage(CommonPage):
    def fetch_order_number(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, OrderLocators.ORDER_NUMBER)
        return self.find_element(By.CSS_SELECTOR, OrderLocators.ORDER_NUMBER).text

    def fetch_order_confirm_message(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, OrderLocators.ORDER_CONFIRM_MESSAGE)
        return self.find_element(By.CSS_SELECTOR, OrderLocators.ORDER_CONFIRM_MESSAGE).text
