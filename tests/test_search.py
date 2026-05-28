import allure

from selenium.webdriver.common.by import By

from utils.driver_setup import get_driver
from pages.main_page import MainPage
from pages.search_page import SearchPage


@allure.feature("Search")
@allure.story("Search relevance")
def test_search_relevance():
    # 1. Подготовка
    driver = get_driver()

    main_page = MainPage(driver)
    search_page = SearchPage(driver)

    with allure.step("Open Datart website"):
        main_page.open_site()

    with allure.step("Accept cookies"):
        main_page.accept_cookies()

    search_word = "iPhone"

    with allure.step(f"Search for product: {search_word}"):
        main_page.search_product(search_word)

    with allure.step("Get all product cards"):
        products = search_page.get_products()

    print(f"Найдено карточек: {len(products)}")

    match_count = 0

    with allure.step("Check relevance of products"):

        for product in products:

            try:

                title = product.find_element(By.XPATH, ".//div[contains(@class,'item-title-holder')]")

                print(title.text)

                if search_word.lower() in title.text.lower():
                    match_count += 1

            except:
                continue

    with allure.step("Validate search results"):

        assert match_count > 0, "Релевантных товаров не найдено"

    driver.quit()
