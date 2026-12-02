class Student:
    """Represent a student in the faculty management system.

    student_id: Student ID
    type student_id: int
    student_name: The student name
    type student_name: str
    """

    def __init__(self, student_id, student_name):
        """Initialize a student.

        student_id: Student ID
        type student_id: int
        student_name: The student name
        type student_name: str
        return: None
        """
        self.__id = student_id
        self.__student_name = student_name

    def get_id(self):
        """Return the student identifier.

        return: The student ID
        type return: int
        """
        return self.__id

    def get_name(self):
        """Return the student's name.

        return: The student name
        type return: str
        """
        return self.__student_name

    def set_name(self, student_name):
        """Update the student's name.

        student_name: The name of the student
        type student_name: str
        return: None
        """
        self.__student_name = student_name


