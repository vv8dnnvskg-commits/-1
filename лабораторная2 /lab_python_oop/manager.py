from __future__ import annotations
from datetime import date
from .employee import Employee


class Manager(Employee):
    """Класс, описывающий руководителя (наследует Employee, добавляет бонус)."""

    def __init__(
        self,
        full_name: str,
        birth_date: str | date,
        organization: str,
        specialty: str,
        salary: float,
        tax_rate: float,
        bonus: float,
    ) -> None:
        """
        Конструктор класса Manager.

        :param bonus: Годовой бонус руководителя (руб.)
        """
        super().__init__(full_name, birth_date, organization, specialty, salary, tax_rate)

        self.__bonus: float = 0.0
        self.bonus = bonus

    @property
    def bonus(self) -> float:
        """Возвращает размер годового бонуса."""
        return self.__bonus

    @bonus.setter
    def bonus(self, value: float) -> None:
        """Устанавливает размер бонуса (неотрицательное число)."""
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Бонус должен быть числом.")
        if value < 0:
            raise ValueError("Бонус не может быть отрицательным.")
        self.__bonus = float(value)

    def calculate_annual_income(self) -> float:
        """
        Перегружает метод родителя: учитывает годовой бонус.
        """
        return round(super().calculate_annual_income() + self.__bonus, 2)

    def __str__(self) -> str:
        """Строковое представление руководителя."""
        return f"{super().__str__()}\nГодовой бонус: {self.__bonus:,.2f} руб."