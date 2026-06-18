import pytest
import allure
from twisted.mail.scripts.mailmail import success


@allure.feature("Главная страница")
class TestMainPage:

    @allure.title("Поиск книги")
    @pytest.mark.find_book
    def test_create_ai_agent(self, main_books_page):
        book_name = "том сойер"
        abra_kadabra_name = "csdfj sjdfawefuwe23094wefjonsdnj"
        success_result = f'Результаты поиска «{book_name}»'
        unsuccess_result = f'Поиск по запросу «{abra_kadabra_name}», не принес результатов'

        main_books_page.open_page()
        main_books_page.accept_city()
        main_books_page.find_book_by_name(abra_kadabra_name, unsuccess_result)
        main_books_page.find_book_by_name(book_name, success_result)
        main_books_page.select_book_by_index(1)
