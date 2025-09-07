from pages.common_page import CommonPage
from locators.my_orders_locators import MyOrdersLocators
from selenium.webdriver.common.by import By


class MyOrdersPage(CommonPage):

    def fetch_order_number(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, MyOrdersLocators.BUTTON_VIEW_ORDER)
        self.find_element(By.CSS_SELECTOR, MyOrdersLocators.BUTTON_VIEW_ORDER).click()
        self.wait_until_element_visible(By.CSS_SELECTOR, MyOrdersLocators.ORDER_NUMBER)
        return self.find_element(By.CSS_SELECTOR, MyOrdersLocators.ORDER_NUMBER).text

    def fetch_my_order_item(self):
        self.wait_until_element_visible(By.XPATH, MyOrdersLocators.ORDERED_ITEM)
        return self.find_elements(By.XPATH, MyOrdersLocators.ORDERED_ITEM)
