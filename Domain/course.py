class Course:
    """Represent a course in the faculty management system.

    course_id: The unique identifier of the course
    type course_id: int
    course_name: The name of the course
    type course_name: str
    professor: The name of the professor who teaches the course
    type professor: str
    """

    def __init__(self, course_id, course_name, professor):
        """Initialize a course.

        course_id: The unique identifier of the course
        type course_id: int
        course_name: The name of the course
        type course_name: str
        professor: The name of the professor who teaches the course
        type professor: str
        return: None
        """
        self.__course_id = course_id
        self.__course_name = course_name
        self.__professor = professor

    def get_id(self):
        """Return the course identifier.

        return: The unique identifier of the course
        type return: int
        """
        return self.__course_id

    def get_name(self):
        """Return the course name.

        return: The name of the course
        type return: str
        """
        return self.__course_name

    def get_professor(self):
        """Return the course professor's name.

        return: The name of the professor who teaches the course
        type return: str
        """
        return self.__professor

    def set_name(self, course_name):
        """Update the course name.

        course_name: The new name of the course
        type course_name: str
        return: None
        """
        self.__course_name = course_name

    def set_professor(self, professor):
        """Update the course professor.

        professor: The new name of the professor who teaches the course
        type professor: str
        return: None
        """
        self.__professor = professor
