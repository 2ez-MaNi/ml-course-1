def average(scores: list[float]) -> float:
    
    return sum(scores) / len(scores)


def add_average_to_students(students: list[dict]) -> None:
    
    for student in students:
        student["average"] = average(student["scores"])


def top_student(students: list[dict]) -> str:
    
    highest = students[0]

    for student in students:
        if student["average"] > highest["average"]:
            highest = student

    return highest["name"]


def passing_students(students: list[dict], threshold: float = 60) -> list[str]:
    
    passed = []

    for student in students:
        if student["average"] >= threshold:
            passed.append(student["name"])

    return passed


def class_average(students: list[dict]) -> float:
    
    total = 0

    for student in students:
        total += student["average"]

    return total / len(students)


def print_report(students: list[dict]) -> None:
    
    for student in students:
        name = student["name"]
        avg = student["average"]

        if avg >= 60:
            status = "Pass"
        else:
            status = "Fail"

        print(f"{name}: {avg:.1f} ({status})")


def most_consistent_student(students: list[dict]) -> str:
    
    most_consistent = students[0]
    smallest_range = max(most_consistent["scores"]) - min(most_consistent["scores"])

    for student in students:
        score_range = max(student["scores"]) - min(student["scores"])

        if score_range < smallest_range:
            smallest_range = score_range
            most_consistent = student

    return most_consistent["name"]

def main() -> None:
    
    students = [
        {"name": "Sara", "scores": [82, 91, 76]},
        {"name": "Ali", "scores": [65, 70, 72]},
        {"name": "Niloofar", "scores": [95, 89, 92]},
        {"name": "Reza", "scores": [40, 45, 50]},
        {"name": "Maryam", "scores": [50, 55, 57]},
    ]

    add_average_to_students(students)

    print_report(students)

    print()
    print("Class average:", round(class_average(students), 1))
    print("Top student:", top_student(students))
    print("Passing students:", passing_students(students))

    assert round(average([10, 20, 30]), 1) == 20.0
    assert all("average" in s for s in students)
    assert top_student(students) == "Niloofar"
    assert passing_students(students) == ["Sara", "Ali", "Niloofar"]

    
    other_class = [
        {"name": "Amir", "scores": [30, 20]},
        {"name": "Hana", "scores": [100, 98, 97, 95]},
        {"name": "Kian", "scores": [61]},
        {"name": "Leila", "scores": [45, 50]},
    ]

    add_average_to_students(other_class)

    print()
    print_report(other_class)
    print("Class average:", round(class_average(other_class), 1))
    print("Top student:", top_student(other_class))
    print("Passing students:", passing_students(other_class))

    assert top_student(other_class) == "Hana"
    assert passing_students(other_class) == ["Hana", "Kian"]

    print("\nAll good!")


if __name__ == "__main__":
    main()
