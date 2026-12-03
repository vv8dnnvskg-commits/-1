from __future__ import annotations
from datetime import date
from .person import Person


class Employee(Person):
    """Класс, описывающий служащего организации."""

    def __init__(
        self,
        full_name: str,
        birth_date: str | date,
        organization: str,
        specialty: str,
        salary: float,
        tax_rate: float = 13.0,
    ) -> None:
        """
        Конструктор класса Employee.

        :param full_name: ФИО служащего
        :param birth_date: Дата рождения
        :param organization: Название организации
        :param specialty: Специальность / должность
        :param salary: Ежемесячный оклад (руб.)
        :param tax_rate: Ставка налога (%)
        """
        super().__init__(full_name, birth_date)

        self.__organization: str = ""
        self.__specialty: str = ""
        self.__salary: float = 0.0
        self.__tax_rate: float = 0.0

        self.organization = organization
        self.specialty = specialty
        self.salary = salary
        self.tax_rate = tax_rate

    @property
    def organization(self) -> str:
        """Возвращает название организации."""
        return self.__organization

    @organization.setter
    def organization(self, value: str) -> None:
        """Устанавливает название организации."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Название организации не может быть пустым.")
        self.__organization = value.strip()

    @property
    def specialty(self) -> str:
        """Возвращает специальность служащего."""
        return self.__specialty

    @specialty.setter
    def specialty(self, value: str) -> None:
        """Устанавливает специальность служащего."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Специальность не может быть пустой.")
        self.__specialty = value.strip()

    @property
    def salary(self) -> float:
        """Возвращает ежемесячный оклад."""
        return self.__salary

    @salary.setter
    def salary(self, value: float) -> None:
        """Устанавливает оклад с проверкой на положительное число."""
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Оклад должен быть числом.")
        if value <= 0:
            raise ValueError("Оклад должен быть больше нуля.")
        self.__salary = float(value)

    @property
    def tax_rate(self) -> float:
        """Возвращает налоговую ставку в процентах."""
        return self.__tax_rate

    @tax_rate.setter
    def tax_rate(self, value: float) -> None:
        """Устанавливает ставку налога в диапазоне от 0 до 100%."""
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Ставка налога должна быть числом.")
        if not (0 <= value <= 100):
            raise ValueError("Ставка налога должна находиться в диапазоне от 0 до 100%.")
        self.__tax_rate = float(value)

    def calculate_annual_income(self) -> float:
        """
        Рассчитывает годовой доход служащего (12 окладов).
        Переопределяется в классе Manager, но не переопределяется в Specialist.
        """
        return round(self.__salary * 12, 2)

    def calculate_annual_tax(self) -> float:
        """Рассчитывает сумму начисленного налога за год."""
        return round(self.calculate_annual_income() * (self.__tax_rate / 100), 2)

    def calculate_net_annual_income(self) -> float:
        """Рассчитывает чистый годовой доход после вычета налога."""
        return round(self.calculate_annual_income() - self.calculate_annual_tax(), 2)

    def __str__(self) -> str:
        """Строковое представление служащего."""
        return (
            f"{super().__str__()}\n"
            f"Организация: {self.__organization}\n"
            f"Специальность: {self.__specialty}\n"
            f"Оклад: {self.__salary:,.2f} руб./мес.\n"
            f"Ставка налога: {self.__tax_rate:.1f}%"
        )