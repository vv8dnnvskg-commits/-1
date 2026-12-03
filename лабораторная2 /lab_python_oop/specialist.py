from __future__ import annotations
from datetime import date
from .employee import Employee


class Specialist(Employee):
    """
    Класс, описывающий профильного специалиста с грейдом.
    Наследует метод calculate_annual_income() от Employee без переопределения.
    """

    ALLOWED_GRADES = ("Junior", "Middle", "Senior", "Lead")

    def __init__(
        self,
        full_name: str,
        birth_date: str | date,
        organization: str,
        specialty: str,
        salary: float,
        tax_rate: float,
        grade: str,
    ) -> None:
        """
        Конструктор класса Specialist.

        :param grade: Квалификационный уровень (Junior, Middle, Senior, Lead)
        """
        super().__init__(full_name, birth_date, organization, specialty, salary, tax_rate)

        self.__grade: str = ""
        self.grade = grade

    @property
    def grade(self) -> str:
        """Возвращает грейд специалиста."""
        return self.__grade

    @grade.setter
    def grade(self, value: str) -> None:
        """Устанавливает грейд из допустимого списка."""
        if not isinstance(value, str) or value not in self.ALLOWED_GRADES:
            allowed = ", ".join(self.ALLOWED_GRADES)
            raise ValueError(f"Грейд должен быть одним из значений: {allowed}.")
        self.__grade = value

    def __str__(self) -> str:
        """Строковое представление специалиста."""
        return f"{super().__str__()}\nГрейд: {self.__grade}"
        