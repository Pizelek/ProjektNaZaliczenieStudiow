from pages.common_page import CommonPage
from locators.account_details_locators import AccountDetailsLocators
from selenium.webdriver.common.by import By

class AccountDetails(CommonPage):
    def set_user_first_name(self, firstname):
        self.wait_until_element_visible(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_FIRST_NAME)
        self.find_element(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_FIRST_NAME).send_keys(firstname)

    def set_user_last_name(self, lastname):
        self.wait_until_element_visible(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_LAST_NAME)
        self.find_element(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_LAST_NAME).send_keys(lastname)

    def clear_current_password(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_PASSWORD_CURRENT)
        self.find_element(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_PASSWORD_CURRENT).clear()

    def set_current_password(self,currentpassword):
        self.wait_until_element_visible(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_PASSWORD_CURRENT)
        self.find_element(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_PASSWORD_CURRENT).send_keys(currentpassword)

    def set_new_password(self, newpassword):
        self.wait_until_element_visible(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_PASSWORD_NEW)
        self.find_element(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_PASSWORD_NEW).send_keys(newpassword)

    def confirm_new_password(self, newpassword):
        self.wait_until_element_visible(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_PASSWORD_CONFIRM)
        self.find_element(By.CSS_SELECTOR, AccountDetailsLocators.INPUT_DETAILS_PASSWORD_CONFIRM).send_keys(newpassword)

    def save_changes(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, AccountDetailsLocators.BUTTON_SAVE_CHANGES)
        self.find_element(By.CSS_SELECTOR, AccountDetailsLocators.BUTTON_SAVE_CHANGES).click()

    def fetch_error_message(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, AccountDetailsLocators.ERROR_MESSAGE_CONTAINER)
        return  self.find_element(By.CSS_SELECTOR, AccountDetailsLocators.ERROR_MESSAGE_CONTAINER).text

    def fetch_success_message(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, AccountDetailsLocators.SUCCESS_MESSAGE_CONTAINER)
        return self.find_element(By.CSS_SELECTOR, AccountDetailsLocators.SUCCESS_MESSAGE_CONTAINER).text
