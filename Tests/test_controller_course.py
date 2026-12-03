from Controller.course_ctrl import CoursesCtrl
from Domain.course import Course
from Repository.course import RepoCourses


def test_course_ctrl_empty():
    repo = RepoCourses()
    ctrl = CoursesCtrl(repo)

    assert list(ctrl.get_all()) == []
    assert ctrl.search_course("Algebra") is None

    try:
        ctrl.modify_course_name(1, "Geometry")
        assert False
    except ValueError:
        assert True
    try:
        ctrl.modify_professor_name(1, "Ioana Pop")
        assert False
    except ValueError:
        assert True
    try:
        ctrl.delete_course(1)
        assert False
    except ValueError:
        assert True
    assert list(ctrl.get_all()) == []


def test_course_ctrl_add_and_auto_increment_id():
    repo = RepoCourses()
    ctrl = CoursesCtrl(repo)

    ctrl.add_course("Algebra", "Crivei Septimiu")
    ctrl.add_course("Calculus", "Anca Grad")
    ctrl.add_course("Algebra", "Another Prof")

    courses = list(ctrl.get_all())
    assert len(courses) == 3
    assert courses[0].get_id() == 1
    assert courses[0].get_name() == "Algebra"
    assert courses[0].get_professor() == "Crivei Septimiu"
    assert courses[1].get_id() == 2
    assert courses[1].get_name() == "Calculus"
    assert courses[1].get_professor() == "Anca Grad"
    assert courses[2].get_id() == 3

    ctrl.delete_course(1)
    ctrl.add_course("Logic", "Lupea")
    courses = list(ctrl.get_all())
    assert len(courses) == 3
    assert courses[2].get_id() == 4
    assert courses[2].get_name() == "Logic"
    assert courses[2].get_professor() == "Lupea"


def test_course_ctrl_add_id_collision():
    repo = RepoCourses()
    repo.add_course(Course(1, "Algebra", "Crivei Septimiu"))
    ctrl = CoursesCtrl(repo)

    try:
        ctrl.add_course("Calculus", "Anca Grad")
        assert False
    except ValueError:
        assert True


def test_course_ctrl_search():
    repo = RepoCourses()
    ctrl = CoursesCtrl(repo)
    ctrl.add_course("Algebra", "Crivei Septimiu")
    ctrl.add_course("Calculus", "Anca Grad")

    assert ctrl.search_course("Algebra") == 1
    assert ctrl.search_course("  Algebra  ") == 1
    assert ctrl.search_course("\tAlgebra\n") == 1
    assert ctrl.search_course("Calculus") == 2
    assert ctrl.search_course("dfg") is None
    assert ctrl.search_course("algebra") is None
    assert ctrl.search_course("") is None
    assert ctrl.search_course("   ") is None


def test_course_ctrl_modify_existing_and_nonexistent():
    repo = RepoCourses()
    ctrl = CoursesCtrl(repo)
    ctrl.add_course("Algebra", "Crivei Septimiu")
    ctrl.add_course("Calculus", "Anca Grad")

    ctrl.modify_course_name(1, "Geometry")
    ctrl.modify_professor_name(2, "Ioana Pop")

    courses = list(ctrl.get_all())
    assert courses[0].get_name() == "Geometry"
    assert courses[0].get_professor() == "Crivei Septimiu"
    assert courses[1].get_name() == "Calculus"
    assert courses[1].get_professor() == "Ioana Pop"

    assert ctrl.search_course("Algebra") is None
    assert ctrl.search_course("Geometry") == 1

    try:
        ctrl.modify_course_name(999, "Inexistent")
        assert False
    except ValueError:
        assert True
    try:
        ctrl.modify_professor_name(999, "Inexistent")
        assert False
    except ValueError:
        assert True
    courses = list(ctrl.get_all())
    assert len(courses) == 2
    assert courses[0].get_name() == "Geometry"
    assert courses[1].get_professor() == "Ioana Pop"


def test_course_ctrl_delete_existing_and_nonexistent():
    repo = RepoCourses()
    ctrl = CoursesCtrl(repo)
    ctrl.add_course("Algebra", "Crivei Septimiu")
    ctrl.add_course("Calculus", "Anca Grad")

    ctrl.delete_course(1)
    courses = list(ctrl.get_all())
    assert len(courses) == 1
    assert courses[0].get_id() == 2
    assert courses[0].get_name() == "Calculus"
    assert ctrl.search_course("Algebra") is None

    try:
        ctrl.delete_course(1)
        assert False
    except ValueError:
        assert True
    try:
        ctrl.delete_course(999)
        assert False
    except ValueError:
        assert True
    assert len(list(ctrl.get_all())) == 1

    ctrl.delete_course(2)
    assert list(ctrl.get_all()) == []