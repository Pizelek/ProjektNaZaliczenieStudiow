from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CommonPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15, 0.5)

    def find_element(self, by, locator):
        return self.driver.find_element(by, locator)

    def find_elements(self, by, locator):
        return self.driver.find_elements(by, locator)

    def switch_to_default_window(self):
        return self.driver.switch_to.default_content()

    def switch_to_alert(self):
        return self.driver.switch_to.alert

    def switch_to_next_window(self):
        current_window = self.driver.current_window_handle
        windows = self.driver.window_handles

        for window in windows:
            if window != current_window:
                self.driver.switch_to.window(window)

    def wait_until_alert_present(self):
        return self.wait.until(EC.alert_is_present())

    def wait_until_frame_available_and_switch_to_it(self, by, locator):
        return self.wait.until(EC.frame_to_be_available_and_switch_to_it((by, locator)))

    def wait_until_element_visible(self, by, locator):
        return self.wait.until(EC.visibility_of_element_located((by, locator)))

    def wait_until_element_present(self, by, locator):
        return self.wait.until(EC.presence_of_element_located((by, locator)))

    def wait_until_element_clickable(self, by, locator):
        return self.wait.until(EC.element_to_be_clickable((by, locator)))

    def wait_until_element_text_present(self, by, locator, text):
        return self.wait.until(EC.text_to_be_present_in_element((by, locator), text))

    def js_click(self, web_element):
        return self.driver.execute_script("arguments[0].click();", web_element)
