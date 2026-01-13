from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Publisher, Book, Shop, Stock
import sys

DSN = 'postgresql://postgres:qwerty0707@localhost/book_shop_db'

engine = create_engine(DSN)
Session = sessionmaker(bind=engine)
session = Session()


def find_books_by_publisher(publisher_name_or_id):
    """
    Находит все книги указанного издателя и магазины, где они есть.
    Можно передать имя издателя (строка) или его id (число).
    """
    query = session.query(Book.title, Shop.name, Stock.count)\
        .join(Stock, Book.id == Stock.id_book)\
        .join(Shop, Stock.id_shop == Shop.id)\
        .join(Publisher, Book.id_publisher == Publisher.id)

    if isinstance(publisher_name_or_id, int):
        query = query.filter(Publisher.id == publisher_name_or_id)
    else:
        query = query.filter(Publisher.name.ilike(f"%{publisher_name_or_id}%"))

    results = query.all()

    if not results:
        print(f"Книги издателя '{publisher_name_or_id}' не найдены.")
        return

    print(f"Книги издателя '{publisher_name_or_id}':")
    for book_title, shop_name, count in results:
        print(f"  Книга: {book_title}")
        print(f"    Магазин: {shop_name}")
        print(f"    В наличии: {count} шт.")
        print("-" * 40)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python find_books.py 'имя издателя'   или   python find_books.py id")
        sys.exit(1)

    search_value = sys.argv[1]

    try:
        search_value = int(search_value)  # если ввели число — ищем по id
    except ValueError:
        pass  # иначе ищем по имени

    find_books_by_publisher(search_value)

    session.close()