from datetime import date

from Domain.course import Course
from Domain.grade import Grade
from Domain.student import Student
from Repository.course import RepoCourses
from Repository.grade import RepoGrades
from Repository.student import RepoStudents


def test_repo_students_empty():
    repo = RepoStudents()
    assert list(repo.get_students()) == []
    assert repo.search_student("Andrei") is None

    try:
        repo.modify_student(1, "Andrei")
        assert False
    except ValueError:
        assert True
    try:
        repo.delete_student(1)
        assert False
    except ValueError:
        assert True
    assert list(repo.get_students()) == []


def test_repo_students_add_and_duplicate():
    repo = RepoStudents()
    student_1 = Student(1, "Andrei")
    student_2 = Student(2, "Ioan")

    repo.add_student(student_1)
    repo.add_student(student_2)

    assert list(repo.get_students()) == [student_1, student_2]

    try:
        repo.add_student(Student(1, "Filip"))
        assert False
    except ValueError:
        assert True

    students = list(repo.get_students())
    assert len(students) == 2
    assert students[0].get_name() == "Andrei"


def test_repo_students_modify_existing_and_nonexistent():
    repo = RepoStudents()
    repo.add_student(Student(1, "Andrei"))
    repo.add_student(Student(2, "Ioan"))

    repo.modify_student(1, "Vasile")
    students = list(repo.get_students())
    assert students[0].get_name() == "Vasile"
    assert students[1].get_name() == "Ioan"

    try:
        repo.modify_student(999, "Fantoma")
        assert False
    except ValueError:
        assert True
    students = list(repo.get_students())
    assert len(students) == 2
    assert students[0].get_name() == "Vasile"
    assert students[1].get_name() == "Ioan"


def test_repo_students_delete_existing_and_nonexistent():
    repo = RepoStudents()
    repo.add_student(Student(1, "Andrei"))
    repo.add_student(Student(2, "Ioan"))

    repo.delete_student(1)
    students = list(repo.get_students())
    assert len(students) == 1
    assert students[0].get_id() == 2
    assert students[0].get_name() == "Ioan"

    try:
        repo.delete_student(1)
        assert False
    except ValueError:
        assert True
    try:
        repo.delete_student(999)
        assert False
    except ValueError:
        assert True
    assert len(list(repo.get_students())) == 1

    repo.delete_student(2)
    assert list(repo.get_students()) == []


def test_repo_students_search():
    repo = RepoStudents()
    repo.add_student(Student(1, "Andrei"))
    repo.add_student(Student(2, "Ioan"))

    assert repo.search_student("Andrei") == 1
    assert repo.search_student("Ioan") == 2
    assert repo.search_student("Inexistent") is None
    assert repo.search_student("andrei") is None
    assert repo.search_student("") is None

    repo.modify_student(1, "Filip")
    assert repo.search_student("Andrei") is None
    assert repo.search_student("Filip") == 1

    repo.delete_student(2)
    assert repo.search_student("Ioan") is None


def test_repo_courses_empty():
    repo = RepoCourses()
    assert list(repo.get_courses()) == []
    assert repo.search_course("Algebra") is None

    try:
        repo.modify_course_name(1, "Logic")
        assert False
    except ValueError:
        assert True
    try:
        repo.modify_course_professor(1, "Lupea")
        assert False
    except ValueError:
        assert True
    try:
        repo.delete_course(1)
        assert False
    except ValueError:
        assert True
    assert list(repo.get_courses()) == []


def test_repo_courses_add_and_duplicate():
    repo = RepoCourses()
    course_1 = Course(1, "Algebra", "Crivei Septimiu")
    course_2 = Course(2, "Calculus", "Anca Grad")

    repo.add_course(course_1)
    repo.add_course(course_2)

    assert list(repo.get_courses()) == [course_1, course_2]

    try:
        repo.add_course(Course(1, "Logic", "Lupea"))
        assert False
    except ValueError:
        assert True

    courses = list(repo.get_courses())
    assert len(courses) == 2
    assert courses[0].get_name() == "Algebra"


def test_repo_courses_modify_existing_and_nonexistent():
    repo = RepoCourses()
    repo.add_course(Course(1, "Algebra", "Crivei Septimiu"))
    repo.add_course(Course(2, "Calculus", "Anca Grad"))

    repo.modify_course_name(1, "Logic")
    repo.modify_course_professor(1, "Lupea")

    courses = list(repo.get_courses())
    assert courses[0].get_name() == "Logic"
    assert courses[0].get_professor() == "Lupea"
    assert courses[1].get_name() == "Calculus"
    assert courses[1].get_professor() == "Anca Grad"

    try:
        repo.modify_course_name(999, "Inexistent")
        assert False
    except ValueError:
        assert True
    try:
        repo.modify_course_professor(999, "Inexistent")
        assert False
    except ValueError:
        assert True
    courses = list(repo.get_courses())
    assert len(courses) == 2
    assert courses[0].get_name() == "Logic"
    assert courses[0].get_professor() == "Lupea"


def test_repo_courses_delete_existing_and_nonexistent():
    repo = RepoCourses()
    repo.add_course(Course(1, "Algebra", "Crivei Septimiu"))
    repo.add_course(Course(2, "Calculus", "Anca Grad"))

    repo.delete_course(1)
    courses = list(repo.get_courses())
    assert len(courses) == 1
    assert courses[0].get_id() == 2
    assert courses[0].get_name() == "Calculus"

    try:
        repo.delete_course(1)
        assert False
    except ValueError:
        assert True
    try:
        repo.delete_course(999)
        assert False
    except ValueError:
        assert True
    assert len(list(repo.get_courses())) == 1

    repo.delete_course(2)
    assert list(repo.get_courses()) == []


def test_repo_courses_search():
    repo = RepoCourses()
    repo.add_course(Course(1, "Algebra", "Crivei Septimiu"))
    repo.add_course(Course(2, "Calculus", "Anca Grad"))

    assert repo.search_course("Algebra") == 1
    assert repo.search_course("Calculus") == 2
    assert repo.search_course("Inexistent") is None
    assert repo.search_course("algebra") is None
    assert repo.search_course("") is None

    # Search after modify and delete
    repo.modify_course_name(1, "Logic")
    assert repo.search_course("Algebra") is None
    assert repo.search_course("Logic") == 1

    repo.delete_course(2)
    assert repo.search_course("Calculus") is None


def test_repo_grades_empty():
    repo = RepoGrades()
    assert list(repo.get_grades()) == []


def test_repo_grades_add_and_duplicate():
    repo = RepoGrades()
    grade_1 = Grade("Andrei", "Algebra", 9, date.today(), 1)
    grade_2 = Grade("Ioan", "Algebra", 8, date.today(), 2)

    repo.add_grade(grade_1)
    repo.add_grade(grade_2)

    assert list(repo.get_grades()) == [grade_1, grade_2]

    try:
        repo.add_grade(Grade("Filip", "Calculus", 10, date.today(), 1))
        assert False
    except ValueError:
        assert True

    grades = list(repo.get_grades())
    assert len(grades) == 2
    assert grades[0].get_student() == "Andrei"