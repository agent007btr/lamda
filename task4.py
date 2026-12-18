def make_rating(students):
    return sorted(students, key=lambda student: (-student[1], student[0].lower()))
def main():
    students = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]
    print("Рейтинг:", make_rating(students))
    print("Исходный список:", students)
    print("Пустой список:", make_rating([]))
if __name__ == "__main__":
    main()