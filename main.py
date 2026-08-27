import asyncio

from unicodedata import category

from database import init_db, async_session
import crud

async def main():
    await init_db()
    while True:
        print('----Меню:----')
        print ('1. Добавить медиа - элемент')
        print ('2.Показать весь каталог')
        print('3. Фильтр по категории(book / movie / game)')
        print('4.Обновить оценку')
        print('5.Удалить элемент')
        print('6.Выход')
        choice = input('Выберите действие (1-6): ').strip()
        if choice == '6':
            print('Выход из программы')
            break
        async with async_session() as session:
            try:
                if choice == '1':
                    title = input('Введите название: ')
                    category = input('Введите категорию: ')
                    rating = int(input('ведите оценку (1-10)'))
                    item = await crud.add_item(session, title, category, rating)
                    print(f'Добавлен {item}')
                elif choice == '2':
                    items = await crud.get_all_items(session)
                    if not items:
                        print('Каталог пуст')
                    else:
                        for item in items:
                            print(f'[{item.id}] {item.title} ({item.category}) - {item.rating}')
                elif choice == '3':
                    category = input('Введите категорию: ')
                    items = await crud.get_items_by_category(session, category)
                    if not items:
                        print('Записей для этой категории не найдено')
                    else:
                        for item in items:
                            print(f'[{item.id}] {item.title} ({item.category}) - {item.rating}')
                elif choice == '4':
                    item_id = int(input('Введите ID элемента для обновления: '))
                    new_rating = int(input('Введите новую оценку: '))
                    update_item = await update_item(session, item_id, new_rating)
                    if update_item:
                        print('Оценка обновлена')
                    else:
                        print('Элемент с таким ID не найден')
                elif choice == '5':
                    item_id = int('Введите ID элемента для удаления: ')
                    success = await crud.delete_item(session, item_id)
                    if success:
                        print('Успешно удалено')
                    else:
                        print('Элемент с таким ID не найден')
                else:
                    print('Неверный ввод')

            except Exception as e:
                print(e)
if __name__ == '__main__':
    asyncio.run(main())