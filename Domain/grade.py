class Grade:
    """Represent a grade assigned to a student for a course.

    student: The name of the student
    type student: str
    course: The name of the course
    type course: str
    grade: The numeric grade
    type grade: int
    date: The date on which the grade was assigned
    type date: date
    grade_id: The unique identifier of the grade
    type grade_id: int
    """

    def __init__(self, student, course, grade, date, grade_id):
        """Initialize a grade.

        student: The name of the student
        type student: str
        course: The name of the course
        type course: str
        grade: The numeric grade
        type grade: int
        date: The date on which the grade was assigned
        type date: date
        grade_id: The unique identifier of the grade
        type grade_id: int
        return: None
        """
        self.__student = student
        self.__course = course
        self.__grade = grade
        self.__date = date
        self.__grade_id = grade_id

    def get_student(self):
        """Return the student name.

        return: The name of the student
        type return: str
        """
        return self.__student

    def get_course(self):
        """Return the course name.

        return: The name of the course
        type return: str
        """
        return self.__course

    def get_grade(self):
        """Return the numeric grade.

        return: The assigned grade
        type return: int
        """
        return self.__grade

    def get_date(self):
        """Return the grade assignment date.

        return: The date on which the grade was assigned
        type return: date
        """
        return self.__date

    def get_id(self):
        """Return the grade identifier.

        return: The unique identifier of the grade
        type return: int
        """
        return self.__grade_id
