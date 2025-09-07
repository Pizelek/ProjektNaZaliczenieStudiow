from pages.common_page import CommonPage
from locators.checkout_locators import CheckoutLocators
from selenium.webdriver.common.by import By


class CheckoutPage(CommonPage):
    def goto_iframe(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, CheckoutLocators.CHECKOUT_HEADER)
        self.wait_until_frame_available_and_switch_to_it(By.CSS_SELECTOR, CheckoutLocators.IFRAME)

    def enter_card_number(self, card_number):
        self.wait_until_element_visible(By.CSS_SELECTOR, CheckoutLocators.INPUT_CARD_NUMBER)
        input_cardnumber = self.find_element(By.CSS_SELECTOR, CheckoutLocators.INPUT_CARD_NUMBER)
        input_cardnumber.send_keys(card_number)

    def enter_expiry_date(self, expiry_date):
        self.wait_until_element_visible(By.CSS_SELECTOR, CheckoutLocators.INPUT_EXPIRY_DATE)
        input_expiry_date = self.find_element(By.CSS_SELECTOR, CheckoutLocators.INPUT_EXPIRY_DATE)
        input_expiry_date.send_keys(expiry_date)

    def enter_cvc_number(self, cvc_number):
        self.wait_until_element_visible(By.CSS_SELECTOR, CheckoutLocators.INPUT_CVC_NUMBER)
        input_cvc_number = self.find_element(By.CSS_SELECTOR, CheckoutLocators.INPUT_CVC_NUMBER)
        input_cvc_number.send_keys(cvc_number)

    def accept_terms_checkbox(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, CheckoutLocators.CHECKBOX_TERMS)
        checkbox = self.find_element(By.CSS_SELECTOR, CheckoutLocators.CHECKBOX_TERMS)
        self.js_click(checkbox)

    def place_order(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, CheckoutLocators.BUTTON_BUY_AND_PAY)
        self.find_element(By.CSS_SELECTOR, CheckoutLocators.BUTTON_BUY_AND_PAY).click()
