from datetime import date

from Controller.course_ctrl import CoursesCtrl
from Controller.grade_ctrl import GradeCtrl
from Controller.student_ctrl import StudentCtrl
from Repository.course import RepoCourses
from Repository.grade import RepoGrades
from Repository.student import RepoStudents


def test_get_3_most_popular_courses():
    repo_students = RepoStudents()
    repo_courses = RepoCourses()
    repo_grades = RepoGrades()

    ctrl_student = StudentCtrl(repo_students)
    ctrl_course = CoursesCtrl(repo_courses)
    ctrl_grades = GradeCtrl(repo_grades, repo_students, repo_courses)

    assert ctrl_grades.get_3_most_popular_courses() == []

    ctrl_student.add_student("Andrei")
    ctrl_student.add_student("Ionut")
    ctrl_student.add_student("Filip")
    ctrl_student.add_student("Simona")

    ctrl_course.add_course("Algebra", "Crivei Septimiu")   # id 1
    ctrl_course.add_course("Calculus", "Anca Grad")        # id 2
    ctrl_course.add_course("Geometry", "Tiberiu Ion")     # id 3
    ctrl_course.add_course("Euclidian geometry", "Popescu Maria")     # id 4

    ctrl_grades.add_grade(1, 1, 10)
    ctrl_grades.add_grade(1, 1, 8)
    ctrl_grades.add_grade(2, 2, 9)

    assert ctrl_grades.get_3_most_popular_courses() == [
        ("Algebra", 1),
        ("Calculus", 1),
    ]

    ctrl_grades.add_grade(2, 1, 7)
    ctrl_grades.add_grade(3, 1, 9)

    ctrl_grades.add_grade(3, 2, 8)

    ctrl_grades.add_grade(1, 4, 10)
    ctrl_grades.add_grade(4, 4, 9)

    ctrl_grades.add_grade(4, 3, 6)

    assert ctrl_grades.get_3_most_popular_courses() == [
        ("Algebra", 3),
        ("Calculus", 2),
        ("Euclidian geometry", 2),
    ]


def test_get_top_20_percent_students():
    repo_students = RepoStudents()
    repo_courses = RepoCourses()
    repo_grades = RepoGrades()

    ctrl_student = StudentCtrl(repo_students)
    ctrl_course = CoursesCtrl(repo_courses)
    ctrl_grades = GradeCtrl(repo_grades, repo_students, repo_courses)

    assert ctrl_grades.get_top_20_percent_students() == []

    ctrl_student.add_student("Andrei")
    ctrl_student.add_student("Ionut")
    ctrl_student.add_student("Filip")
    ctrl_student.add_student("Simona")
    ctrl_student.add_student("Basel")
    ctrl_student.add_student("alex")

    ctrl_course.add_course("Algebra", "Crivei Septimiu")
    ctrl_course.add_course("Calculus", "Anca Grad")

    ctrl_grades.add_grade(1, 1, 8)
    ctrl_grades.add_grade(1, 2, 10)
    assert ctrl_grades.get_top_20_percent_students() == [("Andrei", 9.0)]

    ctrl_grades.add_grade(2, 1, 6)
    ctrl_grades.add_grade(3, 1, 9)
    ctrl_grades.add_grade(3, 2, 10)
    ctrl_grades.add_grade(4, 1, 7)
    ctrl_grades.add_grade(5, 2, 5)

    assert ctrl_grades.get_top_20_percent_students() == [("Filip", 9.5)]

    ctrl_grades.add_grade(6, 1, 10)
    ctrl_grades.add_grade(6, 2, 9)

    assert ctrl_grades.get_top_20_percent_students() == [
        ("alex", 9.5),
        ("Filip", 9.5),
    ]


def test_grade_controller():
    repo_students = RepoStudents()
    repo_courses = RepoCourses()
    repo_grades = RepoGrades()

    ctrl_student = StudentCtrl(repo_students)
    ctrl_course = CoursesCtrl(repo_courses)
    ctrl_grades = GradeCtrl(repo_grades, repo_students, repo_courses)

    ctrl_student.add_student("Andrei")
    ctrl_student.add_student("Ionut")
    ctrl_student.add_student("Filip")
    ctrl_student.add_student("andrei")

    ctrl_course.add_course("Algebra", "Crivei Septimiu")
    ctrl_course.add_course("Calculus", "Anca Grad")
    ctrl_course.add_course("Geometry", "Profescu Ion")

    ctrl_grades.add_grade(1, 1, 10)
    ctrl_grades.add_grade(2, 1, 9)
    ctrl_grades.add_grade(3, 2, 1)

    try:
        ctrl_grades.add_grade(100, 1, 9)
        assert False
    except ValueError:
        assert True

    try:
        ctrl_grades.add_grade(2, 100, 9)
        assert False
    except ValueError:
        assert True

    for bad_grade in [0, -5, 11, 30]:
        try:
            ctrl_grades.add_grade(3, 2, bad_grade)
            assert False
        except ValueError:
            assert True

    for bad_type_grade in [9.5, True, False, "10", None]:
        try:
            ctrl_grades.add_grade(3, 2, bad_type_grade)
            assert False
        except ValueError:
            assert True

    assert len(repo_grades.get_grades()) == 3

    grades = list(ctrl_grades.get_grades())
    assert len(grades) == 3

    assert grades[0].get_id() == 1
    assert grades[0].get_grade() == 10
    assert grades[0].get_student() == "Andrei"
    assert grades[0].get_course() == "Algebra"
    assert grades[0].get_date() == date.today()

    assert grades[1].get_id() == 2
    assert grades[1].get_grade() == 9
    assert grades[1].get_student() == "Ionut"
    assert grades[1].get_course() == "Algebra"
    assert grades[1].get_date() == date.today()

    assert grades[2].get_id() == 3
    assert grades[2].get_grade() == 1
    assert grades[2].get_student() == "Filip"
    assert grades[2].get_course() == "Calculus"
    assert grades[2].get_date() == date.today()


def test_get_grades_by_course_sorted():
    repo_students = RepoStudents()
    repo_courses = RepoCourses()
    repo_grades = RepoGrades()

    ctrl_student = StudentCtrl(repo_students)
    ctrl_course = CoursesCtrl(repo_courses)
    ctrl_grades = GradeCtrl(repo_grades, repo_students, repo_courses)

    ctrl_student.add_student("Andrei")
    ctrl_student.add_student("Ionut")
    ctrl_student.add_student("Filip")
    ctrl_student.add_student("andrei")

    ctrl_course.add_course("Algebra", "Crivei Septimiu")
    ctrl_course.add_course("Calculus", "Anca Grad")
    ctrl_course.add_course("Geometry", "Ion")

    assert ctrl_grades.get_grades_by_course_sorted(999) == []
    assert ctrl_grades.get_grades_by_course_sorted(3) == []

    ctrl_grades.add_grade(2, 1, 8)
    ctrl_grades.add_grade(1, 1, 10)
    ctrl_grades.add_grade(4, 1, 7)
    ctrl_grades.add_grade(1, 1, 6)
    ctrl_grades.add_grade(3, 2, 9)

    sorted_grades = ctrl_grades.get_grades_by_course_sorted(1)
    result = [(g.get_student(), g.get_grade()) for g in sorted_grades]

    assert result == [
        ("Andrei", 6),
        ("andrei", 7),
        ("Andrei", 10),
        ("Ionut", 8),
    ]


def test_grade_reports_keep_duplicate_students_and_courses_separate():
    repo_students = RepoStudents()
    repo_courses = RepoCourses()
    repo_grades = RepoGrades()

    ctrl_student = StudentCtrl(repo_students)
    ctrl_course = CoursesCtrl(repo_courses)
    ctrl_grades = GradeCtrl(repo_grades, repo_students, repo_courses)

    ctrl_student.add_student("Alex")
    ctrl_student.add_student("Alex")
    ctrl_student.add_student("Bob")
    ctrl_course.add_course("Algebra", "Professor 1")
    ctrl_course.add_course("Algebra", "Professor 2")

    ctrl_grades.add_grade(1, 1, 10)
    ctrl_grades.add_grade(2, 1, 1)
    ctrl_grades.add_grade(3, 2, 8)

    assert ctrl_grades.get_top_20_percent_students() == [("Alex", 10.0)]
    assert ctrl_grades.get_3_most_popular_courses() == [
        ("Algebra", 2),
        ("Algebra", 1),
    ]
    assert [
        grade.get_student()
        for grade in ctrl_grades.get_grades_by_course_sorted(1)
    ] == ["Alex", "Alex"]
    assert [
        grade.get_student()
        for grade in ctrl_grades.get_grades_by_course_sorted(2)
    ] == ["Bob"]