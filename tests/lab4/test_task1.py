"""Тесты обычных и взвешенных рекомендаций фильмов."""

import unittest 
from src.lab4.task1 import WatchHistory, Recommender

class RecommenderTests(unittest.TestCase):
    """Проверяет сходство историй и выбор рекомендации."""
    
    def test_recommendation(self):
        """Проверяет рекомендацию на примере из условия."""
        histories = [
            WatchHistory([2, 1, 3]),
            WatchHistory([1, 4, 3]),
            WatchHistory([2, 2, 2, 2, 2, 3]),
        ]
        current = WatchHistory([2, 4])
        recommender = Recommender(histories)

        result = recommender.recommend(current)

        self.assertEqual(result, 3)

    def test_popular_history(self):
        """Учитывает просмотры кандидатов среди всех пользователей."""
        histories = [
            WatchHistory([1, 3]),
            WatchHistory([2, 4, 4]),
            WatchHistory([3, 3, 3]),
        ]
        current = WatchHistory([1, 2])
        recommender = Recommender(histories)

        result = recommender.recommend(current)

        self.assertEqual(result, 3) #проверяет, что рекомендован фильм 3

    def test_no_unwatched(self):
        """Возвращает None, если все подходящие фильмы уже просмотрены."""
        histories = [
            WatchHistory([1, 2]),
        ]
        current = WatchHistory([1, 2])
        recommender = Recommender(histories)

        result = recommender.recommend(current)

        self.assertIsNone(result) #проверяет именно отсутствие рекомендации

    def test_nosimilar_history(self):
        """Возвращает None, если похожих историй нет."""
        histories = [
            WatchHistory([3, 4]),
        ]

        current = WatchHistory([1, 2])
        recommender = Recommender(histories)

        result = recommender.recommend(current)

        self.assertIsNone(result) #проверяет отсутствие рекомендации, если нет похожих историй

    def test_exactly_half_matches(self):
        """Считает историю подходящей при совпадении ровно половины фильмов."""
        current = WatchHistory([1, 2, 3, 4])
        other = WatchHistory([1, 2, 5])
        self.assertTrue(current.is_similar(other))

    def test_less_than_half_matches(self):
        """Отклоняет два совпадения из пяти фильмов."""
        current = WatchHistory([1, 2, 3, 4, 5])
        other = WatchHistory([1, 2, 6])
        self.assertFalse(current.is_similar(other))

    def test_repeats_do_not_increase_similarity(self):
        """Повторные просмотры одного фильма не увеличивают число совпадений."""
        current = WatchHistory([1, 2, 3, 4])
        other = WatchHistory([1, 1, 1, 1, 5])
        self.assertFalse(current.is_similar(other))

    def test_empty_histories(self):
        """Возвращает None, если у сервиса ещё нет историй просмотров."""
        recommender = Recommender([])
        current = WatchHistory([1, 2])
        self.assertIsNone(recommender.recommend(current))

    def test_similarity_fraction(self):
        """Проверяет долю совпадений: три фильма из пяти."""
        current = WatchHistory([1, 2, 3, 4, 5])
        other = WatchHistory([1, 2, 3, 6])
        self.assertAlmostEqual(current.similarity(other), 0.6)

    def test_weight_changes_recommendation(self):
        """Проверяет, что больший вес истории может изменить рекомендацию."""
        current = WatchHistory([1, 2, 3, 4])
        histories = [
            WatchHistory([1, 2, 5, 5, 5]),
            WatchHistory([1, 2, 3, 4, 6, 6]),
        ]
        recommender = Recommender(histories)
        self.assertEqual(recommender.recommend(current), 5)
        self.assertEqual(recommender.recommend_weighted(current), 6) #сравнивает целые индефикаторы
