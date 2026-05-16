import pytest

from main import BooksCollector

class TestBooksCollector:
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.get_books_genre()) == 2

    def test_add_new_book_add_book_with_empty_name(self):
        collector = BooksCollector()
        collector.add_new_book('')
        assert len(collector.get_books_genre()) == 0
    def test_add_new_book__book_with_too_long_name_not_added(self):
        collector = BooksCollector()
        collector.add_new_book('A' * 41)
        assert len(collector.get_books_genre()) == 0
    def test_add_new_book__book_with_name_already_exists_not_added(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Гордость и предубеждение и зомби')
        assert len(collector.get_books_genre()) == 1
        
    @pytest.mark.parametrize('name, genre', [   
        ('Гордость и предубеждение и зомби', 'Ужасы'),
        ('Что делать, если ваш кот хочет вас убить', 'Комедии'),
        ('Гарри Поттер', 'Фантастика'),
        ('Муму', 'Комедии'),
        ('Городок в табакерке', 'Мультфильмы')

    ])
    def test_get_book_genre_returns_genre_by_book_name(self, name, genre):
        collector = BooksCollector()
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)
        assert collector.get_book_genre(name) == genre
    def test_get_books_genre_returns_dictionary_with_books_and_genres(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')
        collector.set_book_genre('Что делать, если ваш кот хочет вас убить', 'Комедии')
        expected_books_genre = {
            'Гордость и предубеждение и зомби': 'Ужасы',
            'Что делать, если ваш кот хочет вас убить': 'Комедии'
        }
        assert collector.get_books_genre() == expected_books_genre
    @pytest.mark.parametrize('name, genre', [
    ('Гарри Поттер', 'Фантастика'),
    ('Городок в табакерке', 'Мультфильмы')
    ])
    def test_set_book_genre_valid_genre(self, name, genre):
        collector = BooksCollector()
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)
        assert collector.get_book_genre(name) == genre
    def test_set_book_genre_invalid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Роман')
        assert collector.get_book_genre('Гордость и предубеждение и зомби') == ''
    def test_set_book_genre_nonexistent_book(self):
        collector = BooksCollector()
        collector.set_book_genre('Хоббит', 'Фантастика')
        assert collector.get_book_genre('Хоббит') is None
    def test_get_book_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')
        collector.set_book_genre('Что делать, если ваш кот хочет вас убить', 'Комедии')
        assert collector.get_books_with_specific_genre('Ужасы') == ['Гордость и предубеждение и зомби']
        assert collector.get_books_with_specific_genre('Комедии') == ['Что делать, если ваш кот хочет вас убить']
    def test_get_book_with_specific_genre_no_books(self):
        collector = BooksCollector()
        assert collector.get_books_with_specific_genre('Фантастика') == []
    def test_get_book_with_specific_genre_invalid_genre(self):
        collector = BooksCollector()
        assert collector.get_books_with_specific_genre('Фентези') == []
    def test_get_books_for_children(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.add_new_book('Муму')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        collector.set_book_genre('Муму', 'Комедии')
        assert collector.get_books_for_children() == ['Гарри Поттер', 'Муму']
    def test_cant_add_book_for_adults_in_children_books(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')
        assert collector.get_books_for_children() == []
    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Городок в табакерке')
        collector.add_book_in_favorites('Городок в табакерке')
        assert collector.get_list_of_favorites_books() == ['Городок в табакерке']
    def test_add_book_in_favorites_nonexistent_book(self):
        collector = BooksCollector()
        collector.add_book_in_favorites('Хоббит')
        assert collector.get_list_of_favorites_books() == []
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Городок в табакерке')
        collector.add_book_in_favorites('Городок в табакерке')
        collector.delete_book_from_favorites('Городок в табакерке')
        assert collector.get_list_of_favorites_books() == []
    def test_get_list_of_favorites_books(self):
        collector = BooksCollector()
        collector.add_new_book('Городок в табакерке')
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Городок в табакерке')
        collector.add_book_in_favorites('Гарри Поттер')
        assert set(collector.get_list_of_favorites_books()) == {'Городок в табакерке', 'Гарри Поттер'}