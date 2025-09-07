from pages.common_page import CommonPage
from locators.address_locators import AddressLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class AddressPage(CommonPage):
    def goto_billing_address(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.LINK_EDIT_MY_BILLING_ADDRESS)
        self.find_element(By.CSS_SELECTOR, AddressLocators.LINK_EDIT_MY_BILLING_ADDRESS).click()

    def goto_shipping_address(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.LINK_EDIT_MY_SHIP_ADDRESS)
        self.find_element(By.CSS_SELECTOR, AddressLocators.LINK_EDIT_MY_SHIP_ADDRESS).click()

    def fetch_success_message(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.SUCCESS_MESSAGE_CONTAINER)
        return self.find_element(By.CSS_SELECTOR, AddressLocators.SUCCESS_MESSAGE_CONTAINER).text

    def fetch_error_message(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.ERROR_MESSAGE_CONTAINER)
        return  self.find_element(By.CSS_SELECTOR, AddressLocators.ERROR_MESSAGE_CONTAINER).text

    def set_billing_details(self, firstname, lastname, country, street, postcode, city, telephone):
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_FIRST_NAME)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_FIRST_NAME).send_keys(firstname)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_LAST_NAME)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_LAST_NAME).send_keys(lastname)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.BUTTON_BILLING_COUNTRY_ARROW)
        self.find_element(By.CSS_SELECTOR, AddressLocators.BUTTON_BILLING_COUNTRY_ARROW).click()
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_COUNTRY)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_COUNTRY).send_keys(country)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_COUNTRY).send_keys(Keys.ENTER)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_STREET)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_STREET).send_keys(street)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_POSTCODE)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_POSTCODE).send_keys(postcode)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_CITY)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_CITY).send_keys(city)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_PHONE)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_BILLING_PHONE).send_keys(telephone)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.BUTTON_SAVE_ADDRESS)
        self.find_element(By.CSS_SELECTOR, AddressLocators.BUTTON_SAVE_ADDRESS).click()

    def set_shipping_details(self, firstname, lastname, country, street, postcode, city):
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_FIRST_NAME)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_FIRST_NAME).send_keys(firstname)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_LAST_NAME)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_LAST_NAME).send_keys(lastname)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.BUTTON_SHIPPING_COUNTRY_ARROW)
        self.find_element(By.CSS_SELECTOR, AddressLocators.BUTTON_SHIPPING_COUNTRY_ARROW).click()
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.BUTTON_SHIPPING_COUNTRY_ARROW)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_COUNTRY).send_keys(country)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_COUNTRY).send_keys(Keys.ENTER)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_STREET)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_STREET).send_keys(street)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_POSTCODE)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_POSTCODE).send_keys(postcode)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_CITY)
        self.find_element(By.CSS_SELECTOR, AddressLocators.INPUT_SHIPPING_CITY).send_keys(city)
        self.wait_until_element_visible(By.CSS_SELECTOR, AddressLocators.BUTTON_SAVE_ADDRESS)
        self.find_element(By.CSS_SELECTOR, AddressLocators.BUTTON_SAVE_ADDRESS).click()
