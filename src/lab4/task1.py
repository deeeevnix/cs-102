"""Рекомендация фильма на основе истории просмотров пользователя."""
from pathlib import Path

class WatchHistory:
    """Хранит просмотры пользователя и сравнивает их с другой историей."""
    def __init__(self, movie_ids):
        """Сохраняет все просмотры и множество уникальных фильмов."""
        self.views = list(movie_ids)
        self.movie_ids = set(self.views)
    def is_similar(self, other_history):
        """Проверяет, содержит ли другая история хотя бы половину наших фильмов."""
        common = self.movie_ids & other_history.movie_ids
        return len(common) * 2 >= len(self.movie_ids)
    def get_candidates(self, other_history):
        """Возвращает фильмы из другой истории, которые пользователь не смотрел."""
        return other_history.movie_ids - self.movie_ids
    def similarity(self, other_history):
        """Возвращает долю наших фильмов, просмотренных другим пользователем."""
        if not self.movie_ids:
            return 0.0
        common = self.movie_ids & other_history.movie_ids
        return len(common) / len(self.movie_ids)

class Recommender:
    """Выбирает фильм по сходству историй и общему количеству просмотров."""
    def __init__(self, histories):
        """Сохраняет истории пользователей сервиса."""
        self.histories = histories
    def recommend(self, current):
        """Возвращает идентификатор рекомендации или None, если кандидатов нет."""
        candidates = set()
        for history in self.histories:
            if current.is_similar(history):
                candidates.update(current.get_candidates(history))
        view_counts = {}
        for history in self.histories:
            for movie_id in history.views:
                if movie_id in candidates:
                    view_counts[movie_id] = view_counts.get(movie_id, 0) + 1
        if not view_counts:
            return None
        return max(view_counts, key=view_counts.get)
    def recommend_weighted(self, current):
        """Выбирает фильм по сумме просмотров с учётом веса похожих историй."""
        scores = {}
        for history in self.histories:
            weight = current.similarity(history)
            if weight < 0.5:
                continue
            for movie_id in history.views:
                if movie_id not in current.movie_ids:
                    scores[movie_id] = scores.get(movie_id, 0) + weight
        if not scores:
            return None
        return max(scores, key=scores.get)

def main():
    """Читает файлы и ввод пользователя, затем выводит рекомендацию."""
    movies_path = Path(__file__).parent / "movies.txt"

    movies = {}

    with open(movies_path, "r", encoding="utf-8") as file:
        for line in file:
            movies_id, title = line.strip().split(",", 1)
            movies[int(movies_id)] = title

    user_input = input()

    if not user_input.strip():
        print("Введите хотя бы один идентификатор фильма")
        return

    movie_ids = []

    try: 
        for value in user_input.strip().split(','):
            movie_ids.append(int(value.strip()))
    except ValueError:
        print("Идентификаторы фильмов должны быть целыми числами")
        return

    if not set(movie_ids).issubset(movies):
        print("Введен неизвестный идентификатор фильма")
        return

    current = WatchHistory(movie_ids)

    history_path = Path(__file__).parent / "history.txt"

    histories = []

    with open(history_path, "r", encoding="utf-8") as file:
        for line in file:
            movie_ids = []

            for value in line.strip().split(','):
                movie_ids.append(int(value))

            histories.append(WatchHistory(movie_ids))

    recommender = Recommender(histories)
    recommended_movie = recommender.recommend(current)

    if recommended_movie is None:
        print('Нет подходящих фильмов')
    else:
        print(movies[recommended_movie])

if __name__ == "__main__":
    main()