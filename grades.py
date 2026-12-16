def average(grades):
    return sum(grades) / len(grades)


if __name__ == "__main__":
    grades = list(map(int, input("Оценки через пробел: ").split()))
    print(f"Средний балл: {average(grades):.2f}")
