from Domain.course import Course
from Validators.course_validator import CourseValidator


class CoursesCtrl:
    """
    Coordinate course operations between the UI and repository.
    """

    def __init__(self, repo):
        """Initialize the course controller.

        repo: RepoCourses
        return: None
        """
        self.__repo = repo
        self.__validator = CourseValidator()
        self.__course_id = 1

    def search_course(self, course_name):
        """Search for a course by name.

        course_name: The name to search for
        type course_name: str
        return: The matching course identifier, or None
        type return: int or None
        """
        name_cleaned = course_name.strip()
        return self.__repo.search_course(name_cleaned)

    def add_course(self, course_name, course_professor):
        """Create and add a course.

        course_name: The name of the course
        type course_name: str
        course_professor: The name of the professor that teach the course
        type course_professor: str
        return: None
        """
        course_name = self.__validator.validate_name(course_name)
        course_professor = self.__validator.validate_professor_name(course_professor)
        course = Course(self.__course_id, course_name, course_professor)
        self.__repo.add_course(course)
        self.__course_id += 1

    def modify_course_name(self, course_id, new_name):
        """Update the name of the course with the specified identifier.

        course_id: The course ID
        type course_id: int
        new_name: The new name for the course
        type new_name: str
        return: None
        """
        new_name = self.__validator.validate_name(new_name)
        self.__repo.modify_course_name(course_id, new_name)

    def modify_professor_name(self, course_id, new_professor):
        """Update the professor of the course with the specified identifier.

        course_id: The course ID
        type course_id: int
        new_professor: The new name for the professor that teach the course
        type new_professor: str
        return: None
        """
        new_professor = self.__validator.validate_professor_name(new_professor)
        self.__repo.modify_course_professor(course_id, new_professor)

    def delete_course(self, course_id):
        """Delete the course with the specified identifier.

        course_id: Course ID
        type course_id: int
        return: None
        """
        self.__repo.delete_course(course_id)

    def get_all(self):
        """Return all stored courses.

        return: All the courses
        type return: list[Course]
        """
        return self.__repo.get_courses()