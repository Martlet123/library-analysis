"""
推荐服务
"""

from typing import List, Dict, Any, Optional
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

from app.models.book import Book
from app.models.record import BorrowRecord
from app.schemas.analysis import BookRecommendation
from app.utils.logger import logger


class RecommendationService:
    """推荐服务"""

    def __init__(self, top_n: int = 10):
        """初始化推荐服务

        Args:
            top_n: 返回推荐数量
        """
        self.top_n = top_n
        logger.info(f"推荐服务初始化完成，top_n={top_n}")

    def recommend_by_content(
        self,
        student_id: str,
        records: List[BorrowRecord],
        books: List[Book]
    ) -> List[BookRecommendation]:
        """基于内容的推荐

        根据学生的历史借阅记录，推荐相似类别的图书

        Args:
            student_id: 学号
            records: 借阅记录
            books: 图书列表

        Returns:
            推荐图书列表
        """
        logger.info(f"开始为学生 {student_id} 进行基于内容的推荐")

        # 分析学生偏好类别
        category_weights = self._analyze_category_preferences(records)

        # 为每本书计算推荐分数
        scored_books = []
        for book in books:
            if self._is_already_borrowed(book.id, records):
                continue

            score = self._calculate_book_score(book, category_weights)
            if score > 0:
                scored_books.append((book, score))

        # 按分数排序，取前top_n个
        scored_books.sort(key=lambda x: x[1], reverse=True)
        recommendations = scored_books[:self.top_n]

        # 转换为推荐对象
        result = [
            BookRecommendation(
                book_id=book.id,
                title=book.title,
                author=book.author,
                category=book.category,
                score=round(score, 2),
                reason=f"基于您对{book.category}类图书的偏好"
            )
            for book, score in recommendations
        ]

        logger.info(f"推荐完成，共推荐{len(result)}本书")
        return result

    def recommend_by_collaborative_filtering(
        self,
        user_item_matrix: np.ndarray,
        current_user_idx: int
    ) -> List[int]:
        """基于协同过滤的推荐

        使用余弦相似度找到相似用户，推荐他们借阅过的图书

        Args:
            user_item_matrix: 用户-物品矩阵
            current_user_idx: 当前用户索引

        Returns:
            推荐图书索引列表
        """
        logger.info("开始协同过滤推荐")

        # 计算余弦相似度
        similarity = cosine_similarity(user_item_matrix)

        # 获取当前用户与其他用户的相似度
        user_similarities = similarity[current_user_idx]

        # 找到最相似的用户（排除自己）
        similar_users = np.argsort(user_similarities)[::-1][1:self.top_n * 2]

        # 收集相似用户借阅过的图书
        recommended_items = {}
        for user_idx in similar_users:
            user_items = np.where(user_item_matrix[user_idx] > 0)[0]
            current_items = np.where(user_item_matrix[current_user_idx] > 0)[0]

            # 只推荐当前用户未借阅的图书
            new_items = set(user_items) - set(current_items)

            for item_idx in new_items:
                recommended_items[item_idx] = (
                    recommended_items.get(item_idx, 0) + user_similarities[user_idx]
                )

        # 按评分排序
        sorted_items = sorted(
            recommended_items.items(),
            key=lambda x: x[1],
            reverse=True
        )[:self.top_n]

        result = [item_idx for item_idx, _ in sorted_items]

        logger.info(f"协同过滤推荐完成，推荐{len(result)}本书")
        return result

    def _analyze_category_preferences(
        self,
        records: List[BorrowRecord]
    ) -> Dict[str, float]:
        """分析类别偏好权重

        Args:
            records: 借阅记录

        Returns:
            类别权重字典
        """
        category_counts = {}

        for record in records:
            category = record.book.category if record.book else "未知"
            category_counts[category] = category_counts.get(category, 0) + 1

        total = len(records) if records else 1

        return {
            category: count / total
            for category, count in category_counts.items()
        }

    def _is_already_borrowed(
        self,
        book_id: str,
        records: List[BorrowRecord]
    ) -> bool:
        """判断图书是否已借阅

        Args:
            book_id: 图书ID
            records: 借阅记录

        Returns:
            是否已借阅
        """
        return any(record.book_id == book_id for record in records)

    def _calculate_book_score(
        self,
        book: Book,
        category_weights: Dict[str, float]
    ) -> float:
        """计算图书推荐分数

        Args:
            book: 图书对象
            category_weights: 类别权重

        Returns:
            推荐分数
        """
        if not book.category:
            return 0.0

        # 基于类别权重的分数
        category_score = category_weights.get(book.category, 0)

        # 基于作者知名度的加分
        author_bonus = 0.1 if book.author else 0.0

        # 基于价格的加权
        price_factor = 1.0
        if book.price:
            price_factor = min(book.price / 100, 1.5)  # 价格越高，权重略高

        return category_score * (1 + author_bonus) * price_factor
