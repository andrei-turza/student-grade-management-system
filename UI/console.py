from colorama import Fore

class Console:
    """
    Provide an interactive console menu for students.txt and courses.
    """

    def __init__(self, ctrl_student, ctrl_course, ctrl_grades):
        """Initialize the console.

        ctrl_student: an entity that control the student
        type ctrl_student: StudentCtrl
        ctrl_course: an entity that control the course
        type ctrl_course: CoursesCtrl
        return: None
        """
        self.__ctrl_student = ctrl_student
        self.__ctrl_course = ctrl_course
        self.__ctrl_grades = ctrl_grades

    def read_integer(self, prompt):
        """Read an integer entered through standard input.

        prompt: The prompt that is displayed before input anything
        type prompt: str
        return: The integer entered by the user
        type return: int
        """
        while True:
            try:
                return int(input(prompt).strip())
            except ValueError:
                print(Fore.RED + "Error: Please input an integer!" + Fore.RESET)

    def menu(self):
        """Print the available console menu options.

        return: None
        """
        print(Fore.YELLOW + "\n------MENU------\n" + Fore.RESET)
        print("1. Add student")
        print("2. Modify student")
        print("3. Delete student")
        print("-------------------")
        print("4. Add course")
        print("5. Modify course")
        print("6. Delete course")
        print("-------------------")
        print("7. Search for a student/course")
        print("8. Assign grades")
        print("9. Display all Courses")
        print("10. Display all Students")
        print("11. Display all Grades")
        print("-------------------")
        print("12. Display the top 3 most popular courses")
        print("13. Display the top 20% students ordered by their average grade across all courses")
        print("0. Exit")
        print("-------------------")

    def display_students(self):
        """Print every student with a formatted header and footer.

        return: None
        """
        print(Fore.LIGHTCYAN_EX + "The list of students.txt: \n" + Fore.RESET)
        print(Fore.LIGHTMAGENTA_EX + "--------------------" + Fore.RESET)
        for student in self.__ctrl_student.get_all():
            print(student.get_id(), student.get_name())
        print(Fore.LIGHTMAGENTA_EX + "--------------------" + Fore.RESET)

    def display_courses(self):
        """Print every course with a formatted header and footer.

        return: None
        """
        print(Fore.LIGHTCYAN_EX + "The list of courses: \n" + Fore.RESET)
        print(Fore.LIGHTMAGENTA_EX + "--------------------" + Fore.RESET)
        for course in self.__ctrl_course.get_all():
            print(course.get_id(), course.get_name(), course.get_professor())
        print(Fore.LIGHTMAGENTA_EX + "--------------------" + Fore.RESET)

    def show_list_of_students(self):
        """Print students.txt in a numbered list for console operations.

        return: None
        """
        list_students = self.__ctrl_student.get_all()
        for student in list_students:
            print(str(student.get_id()) + ". " + student.get_name())

    def show_list_of_courses(self):
        """Print courses in a numbered list for console operations.

        return: None
        """
        list_courses = self.__ctrl_course.get_all()
        if len(list_courses) != 0:
            for course in list_courses:
                print(str(course.get_id()) + ". " + course.get_name() + ". " + course.get_professor())
        else:
            print(Fore.RED + "No courses found!" + Fore.RESET)

    def show(self):
        """Run the interactive console menu loop.

        return: None
        """
        while True:
            self.menu()
            option = self.read_integer("Please chose a option: ")
            if option == 0:
                break
            if option == 10:
                self.display_students()

            if option == 9:
                self.display_courses()

            if option == 1:
                student_name = input("Please provide student name:")
                try:
                    self.__ctrl_student.add_student(student_name)
                    print(Fore.LIGHTGREEN_EX + f"Student {student_name.strip()} was added successfully!" + Fore.RESET)
                except ValueError as error:
                    print(Fore.RED + f"Error: {error}" + Fore.RESET)
            if option == 2:
                self.show_list_of_students()
                student_id = self.read_integer("Please provide student id: ")
                student_name = input("Please provide the new name for student:")
                try:
                    self.__ctrl_student.modify_student(student_id, student_name)
                    print(Fore.LIGHTGREEN_EX + "Student name was updated successfully!" + Fore.RESET)
                except ValueError as error:
                    print(Fore.RED + f"Error: {error}" + Fore.RESET)
            if option == 3:
                self.show_list_of_students()
                student_id = self.read_integer("Please provide student id: ")
                try:
                    self.__ctrl_student.delete_student(student_id)
                    print(Fore.LIGHTGREEN_EX + "The student was deleted successfully!" + Fore.RESET)
                except ValueError as error:
                    print(Fore.RED + f"Error: {error}" + Fore.RESET)
            if option == 4:
                course_name = input("Please provide course name: ")
                professor_name = input("Please provide professor name: ")
                try:
                    self.__ctrl_course.add_course(course_name, professor_name)
                    print(Fore.LIGHTGREEN_EX + f"The {course_name.strip()} course taught by professor {professor_name.strip()} has been added!" + Fore.RESET)
                except ValueError as error:
                    print(Fore.RED + f"Error: {error}" + Fore.RESET)
            if option == 5:
                self.show_list_of_courses()
                course_id = self.read_integer("Please provide course id: ")
                print("What do you want to modify? \n1. Name\n2. Professor")
                option2 = input()

                if option2 == "Name" or option2 == "name" or option2 == "1":
                    new_name = input("Please provide the new name: ")
                    try:
                        self.__ctrl_course.modify_course_name(course_id, new_name)
                        print(Fore.LIGHTGREEN_EX + "Course name was updated!" + Fore.RESET)
                    except ValueError as error:
                        print(Fore.RED + f"Error: {error}" + Fore.RESET)

                if option2 == "Professor" or option2 == "professor" or option2 == "2":
                    new_professor = input("Please provide the new professor name: ")
                    try:
                        self.__ctrl_course.modify_professor_name(course_id, new_professor)
                        print(Fore.LIGHTGREEN_EX + "Professor name for this course was updated" + Fore.RESET)
                    except ValueError as error:
                        print(Fore.RED + f"Error: {error}" + Fore.RESET)

            if option == 6:
                self.show_list_of_courses()
                course_id = self.read_integer("Please provide course id: ")
                try:
                    self.__ctrl_course.delete_course(course_id)
                    print(Fore.LIGHTGREEN_EX + f"Course with id {course_id} was deleted successfully!" + Fore.RESET)
                except ValueError as error:
                    print(Fore.RED + f"Error: {error}" + Fore.RESET)

            if option == 7:
                print("What do you want to search? \n 1. A student \n 2. A course")
                option2 = self.read_integer("Chose an option: ")
                if option2 == 1:
                    student_name = input("Enter the student name: ")
                    value = self.__ctrl_student.search_student(student_name)
                    if value is not None:
                        print(Fore.LIGHTGREEN_EX + f"The student {student_name} is in the list and has the ID: {value}!" + Fore.RESET)
                    else:
                        print(Fore.RED + f"The student {student_name} is not in the list!" + Fore.RESET)
                elif option2 == 2:
                    course_name = input("Enter the course name: ")
                    value = self.__ctrl_course.search_course(course_name)
                    if value is not None:
                        print(Fore.LIGHTGREEN_EX + f"The course {course_name} is in the list and has the ID: {value}!" + Fore.RESET)
                    else:
                        print(Fore.RED + f"The course {course_name} is not in the list!" + Fore.RESET)
            if option == 8:
                self.show_list_of_students()
                student_id = self.read_integer("Please enter student ID: ")
                self.show_list_of_courses()
                course_id = self.read_integer("Please enter the course ID in which the student is enrolled:")
                grade = self.read_integer("Write a grade for the student: ")
                try:
                    self.__ctrl_grades.add_grade(student_id, course_id, grade)
                    print(Fore.LIGHTGREEN_EX + "Grade was assigned successfully!" + Fore.RESET)
                except ValueError as error:
                    print(Fore.RED + f"Error: {error}" + Fore.RESET)

            if option == 11:
                self.show_list_of_courses()
                course_id = self.read_integer("Please provide course id: ")
                self.__ctrl_grades.get_grades_by_course_sorted(course_id)
                for grade in self.__ctrl_grades.get_grades_by_course_sorted(course_id):
                    print("student:",Fore.YELLOW, grade.get_student(), Fore.RESET, "| course:", Fore.YELLOW, grade.get_course(), Fore.RESET, "| grade:", Fore.YELLOW, grade.get_grade(), Fore.RESET)

            if option == 12:
                for course in self.__ctrl_grades.get_3_most_popular_courses():
                    print(f"course: {course[0]} | number of students: {course[1]}")

            if option == 13:
                for student in self.__ctrl_grades.get_top_20_percent_students():
                    print(f"student: {student[0]} | grade: {student[1]}" )