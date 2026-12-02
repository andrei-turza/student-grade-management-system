from colorama import Fore
import pytest

from Repository.student import RepoStudentsFile
from Controller.grade_ctrl import GradeCtrl
from Controller.course_ctrl import CoursesCtrl
from Repository.course import RepoCourses
from Repository.grade import RepoGrades
from Controller.student_ctrl import StudentCtrl
from UI.console import Console

if __name__ == "__main__":
    print(Fore.LIGHTGREEN_EX + "Run all auto tests:" + Fore.RESET)
    pytest.main()

    repo_courses = RepoCourses()
    repo_grades = RepoGrades()
    repo_students = RepoStudentsFile("Files/students.txt")

    ctrl_student = StudentCtrl(repo_students)
    ctrl_course = CoursesCtrl(repo_courses)
    ctrl_grades = GradeCtrl(repo_grades, repo_students, repo_courses)

    """
    if len(list(repo_students.get_students())) == 0:
        ctrl_student.add_student("Andrei")
        ctrl_student.add_student("Ionut")
        ctrl_student.add_student("Filip")
    """
    if len(list(repo_courses.get_courses())) == 0:
        ctrl_course.add_course("Algebra", "Crivei Septimiu")
        ctrl_course.add_course("Calculus", "Anca Grad")
        ctrl_course.add_course("Euclidean Geometry", "Euclid")
        ctrl_course.add_course("Solving Problems", "Mircea Gabi")

    if len(list(repo_grades.get_grades())) == 0:
        ctrl_grades.add_grade(1, 1, 9)
        ctrl_grades.add_grade(1, 1, 7)
        ctrl_grades.add_grade(1, 2, 8)
        ctrl_grades.add_grade(3, 1, 10)
        ctrl_grades.add_grade(3, 2, 9)
        ctrl_grades.add_grade(4, 2, 7)
        ctrl_grades.add_grade(5, 1, 6)
        ctrl_grades.add_grade(5, 2, 5)
        ctrl_grades.add_grade(6, 1, 10)
        ctrl_grades.add_grade(7, 2, 8)
        ctrl_grades.add_grade(7, 4, 9)

    ui = Console(ctrl_student, ctrl_course, ctrl_grades)
    ui.show()



