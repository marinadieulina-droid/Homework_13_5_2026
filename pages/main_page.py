from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class MainPage(BasePage):

    def open_site(self):
        self.driver.get("https://www.datart.cz/")

    def accept_cookies(self):
        cookie_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Souhlasím')]")))

        cookie_button.click()

    def search_product(self, product_name):
        search_input = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='search']")))

        search_input.send_keys(product_name)

        # Нажатие Enter
        search_input.send_keys(Keys.ENTER)
