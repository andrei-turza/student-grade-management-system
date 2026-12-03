from Domain.student import Student
from Validators.student_validator import StudentValidator


class StudentCtrl:
    """
    Coordinate student operations between the UI and repository.
    """

    def __init__(self, repo):
        """Initialize the student controller.
        repo: The repository of Students
        type repo: RepoStudents
        return: None
        """
        self.__repo = repo
        self.__validator = StudentValidator()
        max_id = 0
        for student in self.__repo.get_students():
            if student.get_id() > max_id:
                max_id = student.get_id()
        self.__student_id = max_id + 1

    def search_student(self, student_name):
        """Search for a student by name.

        student_name: The name to search for
        type student_name: str
        return: The matching student identifier, or None
        type return: int or None
        """
        cleaned_name = student_name.strip()
        return self.__repo.search_student(cleaned_name)


    def add_student(self, student_name):
        """Create and add a student.

        student_name: the name of student
        type student_name: str
        return: None
        """
        student_name = self.__validator.validate_name(student_name)
        student = Student(self.__student_id, student_name)
        self.__repo.add_student(student)
        self.__student_id += 1

    def delete_student(self, student_id):
        """Delete the student with the specified identifier.

        student_id: The student ID
        type student_id: int
        return: None
        """
        self.__repo.delete_student(student_id)

    def modify_student(self, student_id, student_new_name):
        """Update the name of the student with the specified identifier.

        student_id: The student ID
        type student_id: int
        student_new_name: The student new name
        type student_new_name: str
        return: None
        """
        student_new_name = self.__validator.validate_name(student_new_name)
        self.__repo.modify_student(student_id, student_new_name)

    def get_all(self):
        """Return all stored students.txt.

        return: all students.txt
        type return: list[Student]
        """
        return self.__repo.get_students()
