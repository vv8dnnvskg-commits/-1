import unittest
from lab_python_oop import Person, Employee, Manager, Specialist


class TestLabPythonOOP(unittest.TestCase):
    def test_abstract_person_cannot_be_instantiated(self) -> None:
        """Нельзя создать экземпляр абстрактного класса Person напрямую."""
        with self.assertRaises(TypeError):
            Person("Тестов Тест", "1990-01-01")  # type: ignore[abstract]

    def test_employee_calculations(self) -> None:
        emp = Employee("Иванов Иван", "1995-05-10", "ООО Ромашка", "Инженер", 100_000, 13.0)
        self.assertEqual(emp.calculate_annual_income(), 1_200_000.0)
        self.assertEqual(emp.calculate_annual_tax(), 156_000.0)
        self.assertEqual(emp.calculate_net_annual_income(), 1_044_000.0)

    def test_manager_overrides_annual_income(self) -> None:
        mgr = Manager("Петрова Анна", "1988-03-15", "ООО Ромашка", "Директор", 200_000, 15.0, 300_000)
        # 200_000 * 12 + 300_000 = 2_700_000
        self.assertEqual(mgr.calculate_annual_income(), 2_700_000.0)
        # 15% от 2_700_000 = 405_000
        self.assertEqual(mgr.calculate_annual_tax(), 405_000.0)

    def test_specialist_inherits_annual_income(self) -> None:
        spec = Specialist("Сидоров Олег", "1999-09-01", "ООО Ромашка", "DevOps", 150_000, 13.0, "Middle")
        self.assertEqual(spec.calculate_annual_income(), 1_800_000.0)
        self.assertEqual(spec.grade, "Middle")

    def test_setters_validation(self) -> None:
        emp = Employee("Иванов Иван", "1995-05-10", "ООО Ромашка", "Инженер", 100_000, 13.0)
        with self.assertRaises(ValueError):
            emp.salary = -10
        with self.assertRaises(ValueError):
            emp.tax_rate = 150
        with self.assertRaises(ValueError):
            emp.birth_date = "2099-12-31"
        with self.assertRaises(ValueError):
            emp.full_name = " "


if __name__ == "__main__":
    unittest.main()