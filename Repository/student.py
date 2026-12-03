from Domain.student import Student


class RepoStudents:
    """Store and manage students.txt in memory.

    This repository does not take constructor parameters.
    """

    def __init__(self):
        """Initialize an empty student repository.

        return: None
        """
        self.__list_students = {}

    def add_student(self, student):
        """Add a student if its identifier is not already used.

        student: A student entity
        type student: Student
        return: None
        """
        student_id = student.get_id()
        if student_id in self.__list_students:
            raise ValueError("The student is already added!")
        self.__list_students[student_id] = student

    def delete_student(self, student_id):
        """Delete the student with the specified identifier.

        student_id: The student ID
        type student_id: int
        return: None
        """
        if student_id not in self.__list_students:
            raise ValueError(f"Student with ID {student_id} does not exist!")
        del self.__list_students[student_id]

    def modify_student(self, student_id, new_name):
        """Update the name of the student with the specified identifier.

        student_id: The student ID
        type student_id: int
        new_name: The new name for the student
        type new_name: str
        return: None
        """
        if student_id not in self.__list_students:
            raise ValueError(f"Student with ID {student_id} does not exist!")
        self.__list_students[student_id].set_name(new_name)

    def search_student(self, student_name):
        """Search for a student by exact name.

        student_name: The name to search for
        type student_name: str
        return: The matching student identifier, or None
        type return: int or None
        """
        for student in self.get_students():
            if student.get_name() == student_name:
                return student.get_id()
        return None

    def get_students(self):
        """Return all stored students.txt.

        return: All the students.txt
        type return: dict_values[Student]
        """
        return self.__list_students.values()


class RepoStudentsFile(RepoStudents):
    """
    Students are loaded from the given file when the repository is created.
    Add, delete, and modify operations save the updated data back to the file.
    """

    def __init__(self, filename):
        """Initialize the repository and load students from a file.

        filename: The path to the file used to store students
        type filename: str
        return: None
        """
        super().__init__()
        self.__filename = filename
        self.__load_from_file()

    def __load_from_file(self):
        """Load students from the file into the repository.

        Missing files are treated as an empty repository.
        return: None
        """
        try:
            with open(self.__filename, "r") as file:
                lines = file.readlines()
                for line in lines:
                    line = line.strip()
                    if line == "":
                        continue
                    student_id, name = line.split(",")
                    student = Student(int(student_id), name)
                    super().add_student(student)
        except FileNotFoundError:
            pass
        except IOError:
            raise IOError("Can't access the data from file " + self.__filename)

    def __save_to_file(self):
        """Save all students in the repository to the file.

        return: None
        """
        try:
            with open(self.__filename, "w") as file:
                students = super().get_students()
                for student in students:
                    student_str = str(student.get_id()) + "," + student.get_name() + "\n"
                    file.write(student_str)
        except IOError:
            raise IOError("Couldn't save data in the file!")

    def add_student(self, student):
        """Add a student and persist the updated repository.

        student: The student entity to add
        type student: Student
        return: None
        """
        super().add_student(student)
        self.__save_to_file()

    def delete_student(self, student_id):
        """Delete a student and persist the updated repository.

        student_id: The identifier of the student to delete
        type student_id: int
        return: None
        """
        super().delete_student(student_id)
        self.__save_to_file()

    def modify_student(self, student_id, new_name):
        """Update a student's name and persist the updated repository.

        student_id: The identifier of the student to modify
        type student_id: int
        new_name: The new name for the student
        type new_name: str
        return: None
        """
        super().modify_student(student_id, new_name)
        self.__save_to_file()