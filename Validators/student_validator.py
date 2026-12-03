class StudentValidator:
    """Validate student data."""

    def validate_name(self, name):
        """Return a trimmed student name or raise ValueError if it is invalid."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Student name cannot be empty!")
        return name.strip()
