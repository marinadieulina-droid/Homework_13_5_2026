from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class SearchPage(BasePage):

    def get_products(self):
        products = self.wait.until(
            EC.presence_of_all_elements_located((By.XPATH, "//div[contains(@class,'product-box')]")))

        return products
