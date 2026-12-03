class RepoCourses:
    """Store and manage courses in memory.

    This repository does not take constructor parameters.
    """

    def __init__(self):
        """Initialize an empty course repository.

        return: None
        """
        self.__list_courses = {}

    def add_course(self, course):
        """Add a course if its identifier is not already used.

        course: The course entity to add to the repository
        type course: Course
        return: None
        """
        course_id = course.get_id()
        if course_id in self.__list_courses:
            raise ValueError("The course is already added!")
        self.__list_courses[course_id] = course

    def delete_course(self, course_id):
        """Delete the course with the specified identifier.

        course_id: The unique identifier of the course to delete
        type course_id: int
        return: None
        """
        if course_id not in self.__list_courses:
            raise ValueError(f"Course with ID {course_id} does not exist!")
        del self.__list_courses[course_id]


    def modify_course_name(self, course_id, new_name):
        """Update the name of the course with the specified identifier.

        course_id: The unique identifier of the course to modify
        type course_id: int
        new_name: The new name of the course
        type new_name: str
        return: None
        """
        if course_id not in self.__list_courses:
            raise ValueError(f"Course with ID {course_id} does not exist!")
        self.__list_courses[course_id].set_name(new_name)

    def modify_course_professor(self, course_id, new_professor):
        """Update the professor of the course with the specified identifier.

        course_id: The unique identifier of the course to modify
        type course_id: int
        new_professor: The new name of the course professor
        type new_professor: str
        return: None
        """
        if course_id not in self.__list_courses:
            raise ValueError(f"Course with ID {course_id} does not exist!")
        self.__list_courses[course_id].set_professor(new_professor)

    def search_course(self, course_name):
        """Search for a course by exact name.

        course_name: The name to search for
        type course_name: str
        return: The matching course identifier, or None
        type return: int or None
        """
        for course in self.get_courses():
            if course.get_name() == course_name:
                return course.get_id()
        return None

    def get_courses(self):
        """Return all stored courses.

        return: All course entities currently stored in the repository
        type return: dict_values[Course]
        """
        return self.__list_courses.values()
