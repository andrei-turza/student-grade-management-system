from Controller.course_ctrl import CoursesCtrl
from Controller.grade_ctrl import GradeCtrl
from Controller.student_ctrl import StudentCtrl
from Repository.course import RepoCourses
from Repository.grade import RepoGrades
from Repository.student import RepoStudents


def test_student_validator_rejects_invalid_names():
    ctrl = StudentCtrl(RepoStudents())

    for name in ["", "   ", None, 123]:
        try:
            ctrl.add_student(name)
            assert False
        except ValueError:
            assert True

    assert list(ctrl.get_all()) == []


def test_student_validator_trims_name_and_rejects_invalid_modify():
    ctrl = StudentCtrl(RepoStudents())
    ctrl.add_student("  Andrei  ")

    student = list(ctrl.get_all())[0]
    assert student.get_name() == "Andrei"
    try:
        ctrl.modify_student(1, " \t ")
        assert False
    except ValueError:
        assert True
    assert student.get_name() == "Andrei"


def test_course_validator_rejects_invalid_fields():
    ctrl = CoursesCtrl(RepoCourses())

    invalid_courses = [
        ("", "Professor"),
        ("Course", "  "),
        (None, "Professor"),
        ("Course", 123),
    ]
    for course_name, professor_name in invalid_courses:
        try:
            ctrl.add_course(course_name, professor_name)
            assert False
        except ValueError:
            assert True

    assert list(ctrl.get_all()) == []


def test_course_validator_trims_fields_and_rejects_invalid_modify():
    ctrl = CoursesCtrl(RepoCourses())
    ctrl.add_course("  Algebra  ", "  Professor  ")

    course = list(ctrl.get_all())[0]
    assert course.get_name() == "Algebra"
    assert course.get_professor() == "Professor"
    try:
        ctrl.modify_course_name(1, "")
        assert False
    except ValueError:
        assert True
    try:
        ctrl.modify_professor_name(1, " ")
        assert False
    except ValueError:
        assert True
    assert course.get_name() == "Algebra"
    assert course.get_professor() == "Professor"


def test_grade_validator_rejects_invalid_assignment():
    students = RepoStudents()
    courses = RepoCourses()
    grades = RepoGrades()
    ctrl = GradeCtrl(grades, students, courses)

    invalid_assignments = [
        (0, 1, 8),
        (True, 1, 8),
        (1, -1, 8),
        (1, False, 8),
        (1, 1, 0),
        (1, 1, 11),
        (1, 1, 8.5),
        (1, 1, True),
        (1, 1, "8"),
    ]
    for student_id, course_id, grade in invalid_assignments:
        try:
            ctrl.add_grade(student_id, course_id, grade)
            assert False
        except ValueError:
            assert True

    assert list(grades.get_grades()) == []
