import argparse


def validate_grades(grades):
    if not grades:
        raise ValueError("Введите хотя бы одну оценку")
    if any(grade < 0 or grade > 10 for grade in grades):
        raise ValueError("Оценки должны быть от 0 до 10")


def average(grades):
    validate_grades(grades)
    return sum(grades) / len(grades)


def required_grade(grades, target):
    validate_grades(grades)
    if not 0 <= target <= 10:
        raise ValueError("Целевой балл должен быть от 0 до 10")

    needed = target * (len(grades) + 1) - sum(grades)
    if needed > 10:
        return None
    return max(0, needed)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", type=int, help="Желаемый средний балл")
    args = parser.parse_args()

    try:
        grades = list(map(int, input("Оценки через пробел: ").split()))
    except ValueError:
        print("Введите целые числа")
        return

    try:
        print(f"Текущий средний балл: {average(grades):.2f} из 10")
        if args.target is not None:
            grade = required_grade(grades, args.target)
            if grade is None:
                print("Одной оценки не хватит")
            else:
                print(f"Минимальная следующая оценка: {grade}")
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
