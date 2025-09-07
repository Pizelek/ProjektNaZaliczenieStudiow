from pages.common_page import CommonPage
from locators.store_locators import StoreLocators
from selenium.webdriver.common.by import By


class StorePage(CommonPage):
    def goto_category_yoga(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, StoreLocators.TILE_CATEGORY_YOGA)
        self.find_element(By.CSS_SELECTOR, StoreLocators.TILE_CATEGORY_YOGA).click()

    def goto_item_toskania(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, StoreLocators.TILE_ITEM_TOSKANIA)
        self.find_element(By.CSS_SELECTOR, StoreLocators.TILE_ITEM_TOSKANIA).click()

    def goto_item_portugaila(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, StoreLocators.TILE_ITEM_PORTUGAILA)
        self.find_element(By.CSS_SELECTOR, StoreLocators.TILE_ITEM_PORTUGAILA).click()

    def add_to_wishlist(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, StoreLocators.LINK_ADD_TO_WISHLIST)
        self.find_element(By.CSS_SELECTOR, StoreLocators.LINK_ADD_TO_WISHLIST).click()

    def goto_wishlist(self):
        self.wait_until_element_visible(By.CSS_SELECTOR, StoreLocators.LINK_GOTO_WISHLIST)
        self.find_element(By.CSS_SELECTOR, StoreLocators.LINK_GOTO_WISHLIST).click()
