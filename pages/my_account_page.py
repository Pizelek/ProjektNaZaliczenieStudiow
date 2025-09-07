from pages.common_page import CommonPage
from locators.my_account_locators import MyAccountLocators
from selenium.webdriver.common.by import By


class MyAccountPage(CommonPage):

    def new_user_registration(self, password, email):
        self.wait_until_element_visible(By.CSS_SELECTOR, MyAccountLocators.INPUT_REGISTER_USER_EMAIL)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.INPUT_REGISTER_USER_EMAIL).send_keys(email)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.INPUT_REGISTER_USER_PASSWORD).send_keys(password)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.BUTTON_REGISTER).click()

    def fetch_my_account_message(self):
        self.wait_until_element_visible(By.XPATH, MyAccountLocators.MY_ACCOUNT_MESSAGE)
        return self.find_element(By.XPATH, MyAccountLocators.MY_ACCOUNT_MESSAGE).text

    def fetch_forgot_password_message(self):
        self.wait_until_element_text_present(By.XPATH, MyAccountLocators.MY_ACCOUNT_ALERT_MESSAGE, 'Wysłano e-mail do zresetowania hasła.')
        return self.find_element(By.XPATH, MyAccountLocators.MY_ACCOUNT_ALERT_MESSAGE).text

    def fetch_error_message(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, MyAccountLocators.ERROR_MY_ACCOUNT_MESSAGE)
        return self.find_element(By.CSS_SELECTOR, MyAccountLocators.ERROR_MY_ACCOUNT_MESSAGE).text

    def fetch_password_error_message(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, MyAccountLocators.ERROR_WRONG_PASSWORD)
        return self.find_element(By.CSS_SELECTOR, MyAccountLocators.ERROR_WRONG_PASSWORD).text

    def login(self,password, username):
        self.wait_until_element_visible(By.CSS_SELECTOR, MyAccountLocators.INPUT_LOGIN_USER)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.INPUT_LOGIN_USER).send_keys(username)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.INPUT_LOGIN_PASSWORD).send_keys(password)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.BUTTON_LOGIN).click()

    def reset_password(self, username):
        self.wait_until_element_visible(By.XPATH, MyAccountLocators.LINK_FORGOT_PASSWORD)
        self.find_element(By.XPATH, MyAccountLocators.LINK_FORGOT_PASSWORD).click()
        self.wait_until_element_visible(By.CSS_SELECTOR, MyAccountLocators.INPUT_FORGOT_PASSWORD_USERNAME)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.INPUT_FORGOT_PASSWORD_USERNAME).send_keys(username)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.BUTTON_RESET_PASSWORD).click()

    def delete_account(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, MyAccountLocators.LINK_DELETE_ACCOUNT)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.LINK_DELETE_ACCOUNT).click()
        self.wait_until_alert_present()
        alert = self.switch_to_alert()
        alert.accept()

    def goto_my_orders_page(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, MyAccountLocators.LINK_MY_ORDERS)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.LINK_MY_ORDERS).click()

    def goto_account_details_page(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, MyAccountLocators.LINK_ACCOUNT_DETAILS)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.LINK_ACCOUNT_DETAILS).click()

    def goto_address_page(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, MyAccountLocators.LINK_MY_ADDRESS)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.LINK_MY_ADDRESS).click()

    def logout(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, MyAccountLocators.BUTTON_LOGOUT)
        self.find_element(By.CSS_SELECTOR, MyAccountLocators.BUTTON_LOGOUT).click()
