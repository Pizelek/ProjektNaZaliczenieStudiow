from .common_page import CommonPage
from locators.home_locators import HomePageLocators
from selenium.webdriver.common.by import By


class HomePage(CommonPage):
    def disable_banner(self):
        self.wait_until_element_clickable(By.CSS_SELECTOR, HomePageLocators.BUTTON_POPUP_CLOSE)
        self.find_element(By.CSS_SELECTOR, HomePageLocators.BUTTON_POPUP_CLOSE).click()

    def goto_my_account(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, HomePageLocators.BUTTON_MY_ACCOUNT)
        self.find_element(By.CSS_SELECTOR, HomePageLocators.BUTTON_MY_ACCOUNT).click()

    def goto_store(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, HomePageLocators.BUTTON_STORE)
        self.find_element(By.CSS_SELECTOR, HomePageLocators.BUTTON_STORE).click()

    def goto_wishlist(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, HomePageLocators.BUTTON_WISHLIST)
        self.find_element(By.CSS_SELECTOR, HomePageLocators.BUTTON_WISHLIST).click()
