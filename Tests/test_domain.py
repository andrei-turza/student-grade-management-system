from datetime import date

from Domain.course import Course
from Domain.grade import Grade
from Domain.student import Student


def test_student_creation_and_getters():
    student = Student(1, "Andrei")
    assert student.get_id() == 1
    assert student.get_name() == "Andrei"


def test_student_set_name():
    student = Student(1, "Andrei")
    student.set_name("Ioan")
    assert student.get_id() == 1
    assert student.get_name() == "Ioan"

    student.set_name("")
    assert student.get_name() == ""


def test_course_creation_and_getters():
    course = Course(1, "Algebra", "Crivei Septimiu")
    assert course.get_id() == 1
    assert course.get_name() == "Algebra"
    assert course.get_professor() == "Crivei Septimiu"


def test_course_setters():
    course = Course(1, "Algebra", "Crivei Septimiu")
    course.set_name("Calculus")
    assert course.get_id() == 1
    assert course.get_name() == "Calculus"
    assert course.get_professor() == "Crivei Septimiu"

    course.set_professor("Anca Grad")
    assert course.get_name() == "Calculus"
    assert course.get_professor() == "Anca Grad"

    course.set_name("")
    course.set_professor("")
    assert course.get_name() == ""
    assert course.get_professor() == ""


def test_grade_creation_and_getters():
    assigned_date = date(2026, 11, 23)
    grade = Grade("Andrei", "Algebra", 9, assigned_date, 1)

    assert grade.get_student() == "Andrei"
    assert grade.get_course() == "Algebra"
    assert grade.get_grade() == 9
    assert grade.get_date() == assigned_date
    assert grade.get_id() == 1