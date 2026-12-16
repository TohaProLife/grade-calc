def average(grades):
    if not grades:
        raise ValueError("Введите хотя бы одну оценку")
    if any(grade < 0 or grade > 10 for grade in grades):
        raise ValueError("Оценки должны быть от 0 до 10")
    return sum(grades) / len(grades)


if __name__ == "__main__":
    try:
        grades = list(map(int, input("Оценки через пробел: ").split()))
    except ValueError:
        print("Введите целые числа")
    else:
        try:
            print(f"Средний балл: {average(grades):.2f} из 10")
        except ValueError as error:
            print(error)
