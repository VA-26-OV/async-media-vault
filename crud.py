from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import session

from models import MediaItem


async def add_item(session: AsyncSession, title: str, category: str, rating: int) -> MediaItem:
    """Добавление новой записи"""
    new_item = MediaItem(title=title, category=category, rating=rating)
    session.add(new_item)
    await session.commit()
    await session.refresh(new_item)
    return new_item


async def get_all_items(session: AsyncSession) -> list[MediaItem]:
    """Получение списка всех записей"""
    results = await session.scalars(select(MediaItem))
    return results.all()

async def get_items_by_category(session: AsyncSession, category: str) -> list[MediaItem]:
    """Фильтрация по категории"""
    results = await session.scalars(select(MediaItem).where(MediaItem.category == category))
    return results.all()
async def update_rating(session: AsyncSession, item_id:int, new_rating: int) ->MediaItem | None:
    """Обновление оценки записи"""
    item = await session.get(MediaItem, item_id)
    if item:
        item.rating = new_rating
        await session.commit()
        await session.refresh(item)
    return item
async def delete_item(session: AsyncSession, item_id: int) -> bool:
    item = await session.get(MediaItem, item_id)
    if item:
        await session.delete(item)
        await session.commit()
        return True
    return False

