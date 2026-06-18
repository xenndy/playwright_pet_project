import allure
from playwright.sync_api import Page, expect

class MainBooksPage:

    def __init__(self, page: Page):
        self.page = page
        self.page_url = 'https://www.chitai-gorod.ru/'
        self.city_popup = page.locator('div[role="popup"] button div[mode="out-in"]').nth(0)
        self.search_field = page.locator('input[id="app-search"]')
        self.search_button = page.locator('button[type="submit"]')
        self.search_result_header = page.locator('div[class="search-page"] h1')
        self.open_catalog_button = page.locator('button[data-testid-button-header="catalog"]')
        self.catalog_menu = page.locator('div[data-testid-modal-catalog="menu"]')
        self.found_items = lambda index: page.locator('div[id="app-products-list-anchor"] article').nth(index)
        self.item_href = lambda index: self.found_items(index).locator('a.product-card__title')

    @allure.step("Открыть главную страницу")
    def open_page(self):
        self.page.goto(self.page_url)
        expect(self.search_field).to_be_visible()

    def accept_city(self):
        self.city_popup.click()

    def find_book_by_name(self, book_name, result_text):
        with (allure.step(f"Найти книгу по названию {book_name}")):
            self.search_field.clear()
            self.search_field.fill(f"{book_name}")
            self.search_button.click()
            self.page.wait_for_timeout(2000)
            expect(self.search_result_header).to_have_text(result_text)

    def select_book_by_index(self, index):
        with allure.step(f"Выбрать книгу по номеру {index}"):
            href = self.item_href(index).get_attribute("href")
            self.found_items(index).click()
            expect(self.page).to_have_url(self.page_url + href.lstrip("/"))

    def open_catalog(self):
        self.open_catalog_button.click()
        expect(self.catalog_menu).to_be_visible()



