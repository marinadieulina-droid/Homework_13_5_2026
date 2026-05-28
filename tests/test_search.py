from selenium.webdriver.common.by import By

from utils.driver_setup import get_driver
from pages.main_page import MainPage
from pages.search_page import SearchPage

# 1. Подготовка
driver = get_driver()

# Создание страниц
main_page = MainPage(driver)
search_page = SearchPage(driver)

# 2. Открытие сайта
main_page.open_site()

# Cookies
main_page.accept_cookies()

# 3. Поиск
search_word = "iPhone"

main_page.search_product(search_word)

# 4. Сбор данных
products = search_page.get_products()

print(f"Найдено карточек: {len(products)}")

# 5. Анализ
match_count = 0

for product in products:

    try:

        # Ищем название товара внутри карточки
        title = product.find_element(By.XPATH, ".//div[contains(@class,'item-title-holder')]")

        print(title.text)

        # Проверка без учета регистра
        if search_word.lower() in title.text.lower():
            match_count += 1

    except:
        continue

# 6. Отчет
if match_count > 0:

    print(f" Тест ПРОЙДЕН. Найдено релевантных товаров: {match_count}")

else:

    print(" Тест УПАЛ. Релевантных товаров нет")

driver.quit()
