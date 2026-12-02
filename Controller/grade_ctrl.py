from datetime import date
import math
from Domain.grade import Grade


class GradeCtrl:
    """Coordinate grade operations between the UI and repositories."""

    def __init__(self, repo_grades, repo_students, repo_courses):
        """Initialize the grade controller.

        repo_grades: The repository that stores grades
        type repo_grades: RepoGrades
        repo_students: The repository that stores students.txt
        type repo_students: RepoStudents
        repo_courses: The repository that stores courses
        type repo_courses: RepoCourses
        return: None
        """
        self.__repo_grades = repo_grades
        self.__repo_students = repo_students
        self.__repo_courses = repo_courses
        self.__grade_id = 1

    def add_grade(self, student_id, course_id, grade_value):
        """Assign a grade to an existing student and course.

        student_id: The identifier of the student
        type student_id: int
        course_id: The identifier of the course
        type course_id: int
        grade_value: The grade to assign, between 1 and 10
        type grade_value: int
        return: None
        """
        if not isinstance(grade_value, int) or isinstance(grade_value, bool):
            raise ValueError("Grade must be an integer!")
        if grade_value < 1 or grade_value > 10:
            raise ValueError("Grade must be between 1 and 10!")

        assigned_date = date.today()
        student_name = None
        for student in self.__repo_students.get_students():
            if student.get_id() == student_id:
                student_name = student.get_name()
                break
        course_name = None
        for course in self.__repo_courses.get_courses():
            if course.get_id() == course_id:
                course_name = course.get_name()
                break
        if student_name is None:
            raise ValueError("Student does not exist!")
        if course_name is None:
            raise ValueError("Course does not exist!")

        grade = Grade(student_name, course_name, grade_value, assigned_date, self.__grade_id)
        self.__grade_id += 1
        self.__repo_grades.add_grade(grade)

    def get_grades(self):
        """Return all stored grades.

        return: All grade entities
        type return: dict_values[Grade]
        """
        return self.__repo_grades.get_grades()

    def get_grades_by_course_sorted(self, course_id):
        """Return grades for a course ordered by student name and grade.

        course_id: The identifier of the course
        type course_id: int
        return: Grades for the course, sorted by student name and grade
        type return: list[Grade]
        """
        course_name = None
        for course in self.__repo_courses.get_courses():
            if course.get_id() == course_id:
                course_name = course.get_name()
                break

        if course_name is None:
            return []

        filtered = []
        for grade in self.__repo_grades.get_grades():
            if grade.get_course() == course_name:
                filtered.append(grade)
        return sorted(filtered, key=lambda g: (g.get_student().lower(), g.get_grade()))

    def get_3_most_popular_courses(self):
        """Return 3 most popular courses.
        return list of tuples (course_name, course_students)
        type return: list[tuple[str, list[Grade]]]
        """
        student_by_course = {}
        for grade in self.__repo_grades.get_grades():
            course_name = grade.get_course()
            student_name = grade.get_student()
            if course_name not in student_by_course:
                student_by_course[course_name] = set()
            student_by_course[course_name].add(student_name)
        course_counts = []
        for course_name, course_students in student_by_course.items():
            course_counts.append((course_name, len(course_students)))
        course_counts.sort(key=lambda item: (-item[1], item[0].lower()))

        if not course_counts:
            return []

        return course_counts[:3]

    def get_top_20_percent_students(self):
        """Return the top 20% students ordered by average grade descending.

        return: List of tuples (student_name, average_grade)
        type return: list[tuple[str, float]]
        """
        grades_by_student = {}

        for grade_obj in self.__repo_grades.get_grades():
            student_name = grade_obj.get_student()
            grade_value = grade_obj.get_grade()

            if student_name not in grades_by_student:
                grades_by_student[student_name] = []
            grades_by_student[student_name].append(grade_value)

        student_averages = []
        for student_name, grades in grades_by_student.items():
            avg_grade = sum(grades) / len(grades)
            student_averages.append((student_name, avg_grade))

        student_averages.sort(key=lambda item: (-item[1], item[0].lower()))

        if not student_averages:
            return []

        top_count = math.ceil(len(student_averages) * 0.2)
        return student_averages[:top_count]
