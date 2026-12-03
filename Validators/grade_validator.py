class GradeValidator:
    """Validate grade assignment data."""

    def validate_assignment(self, student_id, course_id, grade_value):
        """Validate identifiers and grade value for a grade assignment."""
        if not isinstance(student_id, int) or isinstance(student_id, bool) or student_id < 1:
            raise ValueError("Student ID must be a positive integer!")
        if not isinstance(course_id, int) or isinstance(course_id, bool) or course_id < 1:
            raise ValueError("Course ID must be a positive integer!")
        if not isinstance(grade_value, int) or isinstance(grade_value, bool):
            raise ValueError("Grade must be an integer!")
        if grade_value < 1 or grade_value > 10:
            raise ValueError("Grade must be between 1 and 10!")
