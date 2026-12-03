from tabulate import tabulate
from lab_python_oop import Employee, Manager, Specialist

# Номер варианта
VARIANT_N = 28


def create_sample_objects() -> dict[str, Employee]:
    """Создает демонстрационные объекты классов с использованием N = 28."""
    employee = Employee(
        full_name="Иванов Алексей Сергеевич",
        birth_date="1995-04-12",
        organization=f"ООО «ТехноСфера-{VARIANT_N}»",
        specialty="Системный аналитик",
        salary=85_000 + VARIANT_N * 100,
        tax_rate=13.0,
    )

    manager = Manager(
        full_name="Смирнова Елена Викторовна",
        birth_date="1986-11-23",
        organization=f"ООО «ТехноСфера-{VARIANT_N}»",
        specialty="Руководитель отдела разработки",
        salary=180_000 + VARIANT_N * 200,
        tax_rate=15.0,
        bonus=250_000 + VARIANT_N * 500,
    )

    specialist = Specialist(
        full_name="Петров Дмитрий Андреевич",
        birth_date="1998-07-05",
        organization=f"ООО «ТехноСфера-{VARIANT_N}»",
        specialty="Python-разработчик",
        salary=140_000 + VARIANT_N * 150,
        tax_rate=13.0,
        grade="Senior",
    )

    return {
        "1": employee,
        "2": manager,
        "3": specialist,
    }


def demonstrate_object(obj: Employee) -> None:
    """Демонстрирует работу __str__ и всех методов выбранного объекта."""
    print("\n" + "=" * 55)
    print(f"Демонстрация объекта класса: {type(obj).__name__}")
    print("=" * 55)

    # Вывод характеристик и расчетов (внутри вызывается print(self), т.е. __str__)
    obj.display_info()
    print(f"Чистый годовой доход (net): {obj.calculate_net_annual_income():,.2f} руб.")
    print("=" * 55)


def print_comparison_table(objects: dict[str, Employee]) -> None:
    """
    Демонстрирует работу внешнего пакета tabulate:
    выводит сводную таблицу по всем объектам.
    """
    headers = [
        "Класс",
        "ФИО",
        "Специальность",
        "Оклад/мес",
        "Годовой доход",
        "Налог/год",
        "Чистый доход",
    ]
    rows = []
    for obj in objects.values():
        rows.append([
            type(obj).__name__,
            obj.full_name,
            obj.specialty,
            f"{obj.salary:,.2f}",
            f"{obj.calculate_annual_income():,.2f}",
            f"{obj.calculate_annual_tax():,.2f}",
            f"{obj.calculate_net_annual_income():,.2f}",
        ])

    print("\nСводная таблица (сформирована внешним пакетом tabulate):")
    print(tabulate(rows, headers=headers, tablefmt="fancy_grid"))


def demonstrate_validation(employee: Employee) -> None:
    """Демонстрирует работу сеттеров и обработку некорректных данных."""
    print("\n--- Демонстрация валидации в сеттерах ---")
    try:
        employee.salary = -5000
    except ValueError as err:
        print(f"Перехвачена ошибка при задании оклада -5000: {err}")

    try:
        employee.tax_rate = 120
    except ValueError as err:
        print(f"Перехвачена ошибка при задании ставки налога 120%: {err}")

    try:
        employee.birth_date = "2099-01-01"
    except ValueError as err:
        print(f"Перехвачена ошибка при задании даты рождения в будущем: {err}")


def main() -> None:
    objects = create_sample_objects()

    while True:
        print(f"\nЛабораторная работа №2 (Вариант {VARIANT_N}) — Меню демонстрации:")
        print("1. Служащий (Employee)")
        print("2. Руководитель (Manager — переопределяет расчет дохода с бонусом)")
        print("3. Специалист (Specialist — наследует расчет дохода без изменений)")
        print("4. Показать сводную таблицу всех объектов (пакет tabulate)")
        print("5. Проверить валидацию сеттеров")
        print("0. Выход")

        choice = input("Выберите пункт меню: ").strip()

        if choice in objects:
            demonstrate_object(objects[choice])
        elif choice == "4":
            print_comparison_table(objects)
        elif choice == "5":
            demonstrate_validation(objects["1"])
        elif choice == "0":
            print("Работа программы завершена.")
            break
        else:
            print("Некорректный выбор. Введите число от 0 до 5.")


if __name__ == "__main__":
    main()