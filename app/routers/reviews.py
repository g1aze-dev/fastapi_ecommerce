from fastapi import APIRouter, Depends, status, HTTPException
from typing import Annotated, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, insert, update, func
from datetime import datetime

from app.backend.db_depends import get_db
from app.routers.auth import get_current_user
from app.schemas import CreateReview
from app.models import *

router = APIRouter(prefix="/reviews", tags=["reviews"])

@router.get('/all_reviews', response_model=List[Review])  
async def all_reviews(db: Annotated[AsyncSession, Depends(get_db)]):
    """Получение всех активных отзывов"""
    result = await db.execute(
        select(Review)
        .where(Review.is_active == True)
        .order_by(Review.comment_date.desc())
    )
    reviews = result.scalars().all()
    
    if not reviews:
        raise HTTPException(  
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No active reviews found"
        )
    
    return reviews

@router.get('/products_reviews/{product_id}', response_model=List[Review])
async def products_reviews(product_id: int, db: Annotated[AsyncSession, Depends(get_db)]):
    """Получение отзывов для конкретного товара"""
    # Проверяем существование товара
    product = await db.scalar(select(Product).where(Product.id == product_id))
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    result = await db.execute(
        select(Review)
        .where(Review.product_id == product_id, Review.is_active == True)
        .order_by(Review.comment_date.desc())
    )
    reviews = result.scalars().all()
    
    return reviews

@router.post('/add_review/{product_id}')
async def add_review(
    product_id: int,
    db: Annotated[AsyncSession, Depends(get_db)], 
    create_review: CreateReview,
    get_user: Annotated[dict, Depends(get_current_user)]
):
    """Добавление отзыва к товару и обновление рейтинга"""
    if not get_user.get('is_active'):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Your account is not active'
        )
    
    # Проверяем существование товара
    product = await db.scalar(select(Product).where(Product.id == product_id))
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    # Проверяем, не оставлял ли пользователь уже отзыв на этот товар
    existing_review = await db.scalar(
        select(Review)
        .where(
            Review.user_id == get_user['id'],
            Review.product_id == product_id,
            Review.is_active == True
        )
    )
    
    if existing_review:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You have already reviewed this product"
        )
    
    # Добавляем новый отзыв
    await db.execute(
        insert(Review).values(
            user_id=get_user['id'],
            product_id=product_id,
            comment=create_review.comment,
            grade=create_review.grade,
            comment_date=datetime.utcnow()
        )
    )
    
    # Пересчитываем средний рейтинг товара
    avg_rating_result = await db.execute(
        select(func.avg(Review.grade))
        .where(Review.product_id == product_id, Review.is_active == True)
    )
    avg_rating = avg_rating_result.scalar()
    
    # Обновляем рейтинг товара
    await db.execute(
        update(Product)
        .where(Product.id == product_id)
        .values(rating=round(avg_rating, 2) if avg_rating else 0)
    )
    
    await db.commit()
    
    return {
        'status_code': status.HTTP_201_CREATED,
        'transaction': 'Review added successfully',
        'new_rating': round(avg_rating, 2) if avg_rating else 0
    }

@router.delete('/delete_review/{review_id}')
async def delete_review(
    review_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    get_user: Annotated[dict, Depends(get_current_user)]
):
    """Удаление отзыва (только для администраторов)"""
    if not get_user.get('is_admin'):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='You must be admin user for this'
        )
    
    # Находим отзыв
    review = await db.scalar(
        select(Review)
        .where(Review.id == review_id, Review.is_active == True)
    )
    
    if review is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Review not found'
        )
    
    # Мягкое удаление отзыва
    await db.execute(
        update(Review)
        .where(Review.id == review_id)
        .values(is_active=False)
    )
    
    # Пересчитываем средний рейтинг товара после удаления отзыва
    avg_rating_result = await db.execute(
        select(func.avg(Review.grade))
        .where(Review.product_id == review.product_id, Review.is_active == True)
    )
    avg_rating = avg_rating_result.scalar()
    
    # Обновляем рейтинг товара
    await db.execute(
        update(Product)
        .where(Product.id == review.product_id)
        .values(rating=round(avg_rating, 2) if avg_rating else 0)
    )
    
    await db.commit()
    
    return {
        'status_code': status.HTTP_200_OK,
        'transaction': 'Review deleted successfully',
        'new_rating': round(avg_rating, 2) if avg_rating else 0
    }