import pytest
from main import BooksCollector

class TestBooksCollector:

    def test_add_new_book_added_one_book(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')

        assert 'Гордость и предубеждение' in collector.books_genre
        assert collector.books_genre['Гордость и предубеждение'] == ''

    def test_add_new_book_duplicated_book_not_added(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение')
        collector.add_new_book('Гордость и предубеждение')

        assert len(collector.books_genre) == 1

    def test_add_new_book_empty_name_not_added(self):
        collector = BooksCollector()
        collector.add_new_book('')

        assert collector.books_genre == {}

    @pytest.mark.parametrize('book_name, genre', [['Гарри Поттер и философский камень', 'Фантастика'], ['Хоббит', 'Фантастика'], ['Корпорация монстров', 'Мультфильмы']])
    def test_set_book_genre_added_existing_genre(self, book_name, genre):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)

        assert collector.books_genre[book_name] == genre

    @pytest.mark.parametrize('book_name, expected_genre', [['Астрал', 'Ужасы'], ['Несуществующая книга', None]])
    def test_get_book_genre(self, book_name, expected_genre):
        collector = BooksCollector()
        collector.add_new_book('Астрал')
        collector.set_book_genre('Астрал', 'Ужасы')

        assert collector.get_book_genre(book_name) == expected_genre

    def test_get_books_with_specific_genre_returned_books(self):
        collector = BooksCollector()
        collector.add_new_book('Убийство в Восточном экспрессе')
        collector.add_new_book('Девушка с татуировкой дракона')
        collector.set_book_genre('Убийство в Восточном экспрессе', 'Детективы')
        collector.set_book_genre('Девушка с татуировкой дракона', 'Детективы')

        assert collector.get_books_with_specific_genre('Детективы') == ['Убийство в Восточном экспрессе', 'Девушка с татуировкой дракона']

    def test_get_books_genre_returned_list_genres(self):
        collector = BooksCollector()
        collector.add_new_book('Маугли')
        collector.set_book_genre('Маугли', 'Мультфильмы')

        assert collector.get_books_genre() == {'Маугли': 'Мультфильмы'}

    def test_get_books_for_children_returned_books_for_kids(self):
        collector = BooksCollector()
        collector.add_new_book('Маугли')
        collector.add_new_book('Хоббит')
        collector.add_new_book('Девушка с татуировкой дракона')
        collector.set_book_genre('Маугли', 'Мультфильмы')
        collector.set_book_genre('Хоббит', 'Фантастика')
        collector.set_book_genre('Девушка с татуировкой дракона', 'Детективы')

        assert collector.get_books_for_children() == ['Маугли', 'Хоббит']

    def test_add_book_in_favorites_book_added_to_favories(self):
        collector = BooksCollector()
        collector.add_new_book('Двенадцать стульев')
        collector.add_book_in_favorites('Двенадцать стульев')

        assert 'Двенадцать стульев' in collector.favorites

    def test_delete_book_from_favorites_book_is_deleted(self):
        collector = BooksCollector()
        collector.add_new_book('Двенадцать стульев')
        collector.add_book_in_favorites('Двенадцать стульев')
        collector.delete_book_from_favorites('Двенадцать стульев')

        assert 'Двенадцать стульев' not in collector.favorites

    def test_get_list_of_favorites_books_received_list(self):
        collector = BooksCollector()
        collector.add_new_book('Убийство в Восточном экспрессе')
        collector.add_book_in_favorites('Убийство в Восточном экспрессе')

        assert collector.get_list_of_favorites_books() == ['Убийство в Восточном экспрессе']
