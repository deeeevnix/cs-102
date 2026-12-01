"""разбивка участников опроса по возрастам"""
import sys

class Respondent:
    """Хранит ФИО и возраст участника опроса"""

    def __init__(self, full_name, age):
        """Сохраняет ФИО и возраст"""
        self.full_name = full_name
        self.age = age

    def __str__(self):
        """Возвращает участника в формате 'ФИО (возраст)'"""
        return f"{self.full_name} ({self.age})"

class AgeGroup:
    """Хранит границы возрастной группы и её участников"""
    def __init__(self, low, up=None):
        """Сохраняет границы и создаёт пустой список участников"""
        self.lower = low
        self.upper = up
        self.respondents = []

    def contains(self, age):
        """Проверяет, входит ли возраст в границы группы включительно"""
        if self.upper is None:
            return age >= self.lower
        return self.lower <= age <= self.upper

    def label(self):
        """Возвращает метку возрастной группы"""
        if self.upper is None:
            return f"{self.lower}+"
        return f"{self.lower}-{self.upper}"

class Survey:
    """Распределяет участников опроса по возрастным группам"""

    def __init__(self, boundaries):
        """Создаёт возрастные группы по верхним границам возрастов"""
        self.groups = []
        low = 0

        for up in boundaries:
            self.groups.append(AgeGroup(low, up))
            low = up + 1
        self.groups.append(AgeGroup(low))

    def add_respondent(self, respondent):
        """Добавляет участника в соответствующую возрастную группу"""
        for group in self.groups:
            if group.contains(respondent.age):
                group.respondents.append(respondent)
                return

    def format_groups(self):
        """Возвращает строки непустых групп от старшей к младшей"""
        lines = []

        for group in reversed(self.groups):
            if not group.respondents:
                continue
            people = sorted(
                group.respondents,
                key=lambda person: (-person.age, person.full_name),
            )
            names = ', '.join(str(person) for person in people)
            lines.append(f"{group.label()}: {names}")
    
        return lines

def main():
    """Читает границы и участников, затем выводит непустые возрастные группы"""
    boundaries = []

    try:
        for value in sys.argv[1:]:
            boundaries.append(int(value))
    except ValueError:
        print("Границы возрастных групп должны быть целыми числами")
        return

    if not boundaries:
        print("Укажите границы возрастных групп")
        return

    previous = -1

    for boundary in boundaries:
        if boundary <= previous:
            print("Границы должны быть неотрицательными и строго возрастать")
            return

        previous = boundary

    survey = Survey(boundaries)

    for line in sys.stdin:
        line = line.strip()

        if line == "END":
            break

        try:
            full_name, age_text = line.rsplit(",", 1)
            full_name = full_name.strip()
            age = int(age_text)
        except ValueError:
            print("Введите участника в формате: ФИО,возраст")
            return

        if not full_name or not 0 <= age <= 123:
            print("Укажите непустое ФИО и возраст от 0 до 123")
            return

        survey.add_respondent(Respondent(full_name, age))

    for line in survey.format_groups():
        print(line)


if __name__ == "__main__":
    main()