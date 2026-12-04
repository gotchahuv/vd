"""Консольный калькулятор без сторонних зависимостей."""

import math
import operator


OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "**": operator.pow,
    "%": operator.mod,
}


def calculate(first: float, operation: str, second: float) -> float:
    """Выполнить операцию над двумя конечными действительными числами."""
    if operation not in OPERATIONS:
        raise ValueError("Неизвестная операция. Доступны: +, -, *, /, **, %.")
    if not math.isfinite(first) or not math.isfinite(second):
        raise ValueError("Введите конечные числа.")
    if operation in ("/", "%") and second == 0:
        raise ValueError("Делить на ноль нельзя.")
    try:
        result = OPERATIONS[operation](first, second)
    except (OverflowError, ZeroDivisionError) as error:
        raise ValueError("Результат слишком большой или операция не определена.") from error
    if isinstance(result, complex):
        raise ValueError("Калькулятор поддерживает только действительные числа.")
    if not math.isfinite(result):
        raise ValueError("Результат слишком большой.")
    return result


def read_value(prompt: str) -> str:
    value = input(prompt).strip()
    if value.lower() in ("q", "quit", "exit", "выход"):
        raise EOFError
    return value


def read_number(prompt: str) -> float:
    try:
        return float(read_value(prompt).replace(",", "."))
    except ValueError as error:
        raise ValueError("Введите число, например 12 или -3,5.") from error


def main() -> None:
    print("Калькулятор — операции: +, -, *, /, ** (степень), % (остаток).")
    print("Для завершения введите q или выход в любом поле.")
    while True:
        try:
            first = read_number("Первое число: ")
            operation = read_value("Операция: ")
            second = read_number("Второе число: ")
            result = calculate(first, operation, second)
            print(f"Результат: {result:.12g}\n")
        except ValueError as error:
            print(f"Ошибка: {error}\n")
        except (EOFError, KeyboardInterrupt):
            print("\nДо свидания!")
            break


if __name__ == "__main__":
    main()
