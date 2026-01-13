import json
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Publisher, Shop, Book, Stock, Sale

# Адрес БД
DSN = 'postgresql://postgres:qwerty0707@localhost/book_shop_db'

engine = create_engine(DSN)

# Создаём таблицы (если их нет)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

# Загружаем данные из файла
with open('tests_data.json', 'r', encoding='utf-8') as fd:
    data = json.load(fd)

for record in data:
    model = {
        'publisher': Publisher,
        'shop': Shop,
        'book': Book,
        'stock': Stock,
        'sale': Sale,
    }[record.get('model')]

    session.add(model(id=record.get('pk'), **record.get('fields')))

session.commit()
session.close()

print("Данные успешно загружены в базу!")