from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import date, datetime


class Person(ABC):
    """Абстрактный базовый класс, описывающий человека."""

    def __init__(self, full_name: str, birth_date: str | date) -> None:
        """
        Конструктор базового класса Person.

        :param full_name: ФИО человека
        :param birth_date: Дата рождения (объект date или строка 'YYYY-MM-DD')
        """
        self.__full_name: str = ""
        self.__birth_date: date = date(1900, 1, 1)

        # Инициализация через сеттеры для проверки ограничений
        self.full_name = full_name
        self.birth_date = birth_date

    @property
    def full_name(self) -> str:
        """Возвращает ФИО человека."""
        return self.__full_name

    @full_name.setter
    def full_name(self, value: str) -> None:
        """Устанавливает ФИО с проверкой типа и непустого значения."""
        if not isinstance(value, str) or len(value.strip()) < 2:
            raise ValueError("ФИО должно быть непустой строкой (минимум 2 символа).")
        self.__full_name = value.strip()

    @property
    def birth_date(self) -> date:
        """Возвращает дату рождения."""
        return self.__birth_date

    @birth_date.setter
    def birth_date(self, value: str | date) -> None:
        """Устанавливает дату рождения с проверкой корректности диапазона."""
        if isinstance(value, str):
            try:
                parsed_date = datetime.strptime(value, "%Y-%m-%d").date()
            except ValueError as exc:
                raise ValueError(
                    "Дата рождения должна быть в формате 'YYYY-MM-DD'."
                ) from exc
        elif isinstance(value, date):
            parsed_date = value
        else:
            raise TypeError("Дата рождения должна быть строкой или объектом datetime.date.")

        if parsed_date > date.today():
            raise ValueError("Дата рождения не может быть в будущем.")
        if parsed_date < date(1900, 1, 1):
            raise ValueError("Дата рождения не может быть раньше 1900-01-01.")

        self.__birth_date = parsed_date

    def get_age(self) -> int:
        """Вычисляет количество полных лет."""
        today = date.today()
        age = today.year - self.__birth_date.year
        if (today.month, today.day) < (self.__birth_date.month, self.__birth_date.day):
            age -= 1
        return age

    @abstractmethod
    def calculate_annual_income(self) -> float:
        """Абстрактный метод расчета годового дохода (до вычета налогов)."""

    @abstractmethod
    def calculate_annual_tax(self) -> float:
        """Абстрактный метод расчета суммы начисленного годового налога."""

    def display_info(self) -> None:
        """Выводит характеристики объекта, годовой доход и сумму налога."""
        print(self)
        print(f"Возраст: {self.get_age()} лет")
        print(f"Годовой доход (gross): {self.calculate_annual_income():,.2f} руб.")
        print(f"Сумма годового налога: {self.calculate_annual_tax():,.2f} руб.")

    def __str__(self) -> str:
        """Строковое представление объекта."""
        return (
            f"ФИО: {self.__full_name}\n"
            f"Дата рождения: {self.__birth_date.strftime('%d.%m.%Y')}"
        )