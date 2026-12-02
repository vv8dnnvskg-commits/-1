
import sys
import math
import argparse

def parse_args():
    parser = argparse.ArgumentParser(
        description="Решение квадратного и биквадратного уравнений"
    )

    parser.add_argument("a", nargs="?", type=str, help="Коэффициент A")
    parser.add_argument("b", nargs="?", type=str, help="Коэффициент B")
    parser.add_argument("c", nargs="?", type=str, help="Коэффициент C")

    parser.add_argument(
        "--mode",
        choices=["quadratic", "biquadratic"],
        default="biquadratic",
        help="Тип уравнения"
    )

    return parser.parse_args()


def input_coefficient(prompt, value=None):
    """Получение корректного действительного коэффициента."""
    while True:
        if value is not None:
            text = value
            value = None
        else:
            text = input(prompt)

        try:
            number = float(text)
            if math.isfinite(number):
                return number
        except ValueError:
            pass

        print("Ошибка! Введите действительное число.")


def get_roots(a, b, c):
    """Решение обычного квадратного уравнения."""
    if a == 0:
        if b == 0:
            return [] if c != 0 else None
        return [-c / b]

    d = b * b - 4 * a * c

    if d < 0:
        return []
    if d == 0:
        return [-b / (2 * a)]

    sqrt_d = math.sqrt(d)
    return [
        (-b - sqrt_d) / (2 * a),
        (-b + sqrt_d) / (2 * a)
    ]


def solve_biquadratic(a, b, c):
    """Решение уравнения a*x^4 + b*x^2 + c = 0."""
    if a == 0:
        return get_roots(b, 0, c)

    d = b * b - 4 * a * c
    print(f"Дискриминант D = {d}")

    if d < 0:
        return []

    t_roots = get_roots(a, b, c)
    roots = []

    for t in t_roots:
        if t > 0:
            roots.append(-math.sqrt(t))
            roots.append(math.sqrt(t))
        elif t == 0:
            roots.append(0.0)

    # Удаляем возможные повторения и округляем результат.
    return sorted(set(round(x, 10) for x in roots))


def main():
    args = sys.argv[1:]

    if args and args[0] == "--quadratic":
        mode = "quadratic"
        args = args[1:]
    elif args:
        mode = "biquadratic"
    else:
        print("Выберите уравнение:")
        print("1 — квадратное")
        print("2 — биквадратное")
        choice = input("Ваш выбор: ")
        while choice not in ("1", "2"):
            choice = input("Введите 1 или 2: ")
        mode = "quadratic" if choice == "1" else "biquadratic"

    prompts = ["Введите коэффициент A: ",
               "Введите коэффициент B: ",
               "Введите коэффициент C: "]

    values = []
    for i in range(3):
        value = args[i] if i < len(args) else None
        values.append(input_coefficient(prompts[i], value))

    a, b, c = values

    if mode == "quadratic":
        print(f"Уравнение: {a}*x^2 + {b}*x + {c} = 0")
        roots = get_roots(a, b, c)
    else:
        print(f"Уравнение: {a}*x^4 + {b}*x^2 + {c} = 0")
        if a != 0:
            print(f"Дискриминант D = {b*b - 4*a*c}")
        roots = solve_biquadratic(a, b, c)

    if roots is None:
        print("Уравнение имеет бесконечно много корней.")
    elif len(roots) == 0:
        print("Действительных корней нет.")
    else:
        print(f"Найдено действительных корней: {len(roots)}")
        for i, root in enumerate(roots, 1):
            print(f"x{i} = {root}")


if __name__ == "__main__":
    main()
