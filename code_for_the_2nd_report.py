# プログラムの説明:
# このプログラムは、複数の学生の成績を管理し、合計点と平均点を計算し、
# 最も成績の良い学生を見つけます。
def run(students):
    best_score = 0
    best_student_name = ""

    for st, grades in students.items():
        total = sum(grades)
        avg = total / len(grades)

        if total > best_score:
            best_score = total
            best_student_name = st

        print(f"Student: {st}, Total: {total}, Average: {avg}")

    return best_student_name, best_score


students = {
    "Alice": [85, 90, 78],
    "Bob": [92, 88, 84],
    "Charlie": [70, 75, 80],
    "David": [95, 85, 90]
}

top_student, top_score = run(students)
print(f"Best student: {top_student} with total score: {top_score}")