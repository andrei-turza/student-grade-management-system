class RepoGrades:
    """Store and manage grades in memory.

    This repository does not take constructor parameters.
    """

    def __init__(self):
        """Initialize an empty grade repository.

        return: None
        """
        self.__list_grades = {}

    def add_grade(self, grade):
        """Add a grade if its identifier is not already used.

        grade: The grade entity to add to the repository
        type grade: Grade
        return: None
        """
        grade_id = grade.get_id()
        if grade_id in self.__list_grades:
            raise ValueError("The grade is already added!")
        self.__list_grades[grade_id] = grade

    def get_grades(self):
        """Return all stored grades.

        return: All grade entities currently stored in the repository
        type return: dict_values[Grade]
        """
        return self.__list_grades.values()