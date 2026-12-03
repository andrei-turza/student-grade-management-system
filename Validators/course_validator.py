class CourseValidator:
    """Validate course data."""

    def validate_name(self, name):
        """Return a trimmed course name or raise ValueError if it is invalid."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Course name cannot be empty!")
        return name.strip()

    def validate_professor_name(self, professor_name):
        """Return a trimmed professor name or raise ValueError if it is invalid."""
        if not isinstance(professor_name, str) or not professor_name.strip():
            raise ValueError("Professor name cannot be empty!")
        return professor_name.strip()
