"""Тесты распределения участников по возрастным группам."""

import unittest
from src.lab4.task2 import AgeGroup, Respondent, Survey


class AgeGroupTests(unittest.TestCase):
    """Проверяет границы возрастных групп."""

    def test_inclusive_boundaries(self):
        """Включает обе границы и исключает соседние возраста."""
        group = AgeGroup(19, 25)

        self.assertFalse(group.contains(18))
        self.assertTrue(group.contains(19))
        self.assertTrue(group.contains(25))
        self.assertFalse(group.contains(26))

    def test_open_upper_boundary(self):
        """Проверяет последнюю группу без верхней границы."""
        group = AgeGroup(101)

        self.assertFalse(group.contains(100))
        self.assertTrue(group.contains(101))
        self.assertTrue(group.contains(123))
        self.assertEqual(group.label(), "101+")

class SurveyTests(unittest.TestCase):
    """Проверяет распределение участников и формат вывода."""

    def test_group_order_and_sorting(self):
        """Сортирует группы и участников, пропуская пустые группы."""
        survey = Survey([18, 25])

        survey.add_respondent(Respondent("Иванов Борис", 30))
        survey.add_respondent(Respondent("Соколов Андрей", 15))
        survey.add_respondent(Respondent("Иванов Андрей", 30))
        survey.add_respondent(Respondent("Петров Виктор", 40))

        self.assertEqual(
            survey.format_groups(),
            [
                "26+: Петров Виктор (40), Иванов Андрей (30), Иванов Борис (30)",
                "0-18: Соколов Андрей (15)",
            ],
        )

    def test_empty_survey(self):
        """Не выводит группы, если участников нет."""
        survey = Survey([18, 25])

        self.assertEqual(survey.format_groups(), [])