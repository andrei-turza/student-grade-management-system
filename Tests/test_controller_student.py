from Controller.student_ctrl import StudentCtrl
from Domain.student import Student
from Repository.student import RepoStudents


def test_student_ctrl_empty():
    repo = RepoStudents()
    ctrl = StudentCtrl(repo)

    assert list(ctrl.get_all()) == []
    assert ctrl.search_student("Andrei") is None

    try:
        ctrl.modify_student(1, "Andreea")
        assert False
    except ValueError:
        assert True
    try:
        ctrl.delete_student(1)
        assert False
    except ValueError:
        assert True
    assert list(ctrl.get_all()) == []


def test_student_ctrl_add_and_auto_increment_id():
    repo = RepoStudents()
    ctrl = StudentCtrl(repo)

    ctrl.add_student("Andrei")
    ctrl.add_student("Ioan")
    ctrl.add_student("Andrei")

    students = list(ctrl.get_all())
    assert len(students) == 3
    assert students[0].get_id() == 1
    assert students[0].get_name() == "Andrei"
    assert students[1].get_id() == 2
    assert students[1].get_name() == "Ioan"
    assert students[2].get_id() == 3
    assert students[2].get_name() == "Andrei"

    ctrl.delete_student(1)
    ctrl.add_student("Filip")
    students = list(ctrl.get_all())
    assert len(students) == 3
    assert students[2].get_id() == 4
    assert students[2].get_name() == "Filip"

def test_student_ctrl_search():
    repo = RepoStudents()
    ctrl = StudentCtrl(repo)
    ctrl.add_student("Andrei")
    ctrl.add_student("Ioan")

    assert ctrl.search_student("Andrei") == 1
    assert ctrl.search_student("   Andrei   ") == 1
    assert ctrl.search_student("\tAndrei\n") == 1
    assert ctrl.search_student("Ioan") == 2
    assert ctrl.search_student("asdfsa") is None
    assert ctrl.search_student("andrei") is None
    assert ctrl.search_student("") is None
    assert ctrl.search_student("   ") is None


def test_student_ctrl_modify_existing_and_nonexistent():
    repo = RepoStudents()
    ctrl = StudentCtrl(repo)
    ctrl.add_student("Andrei")
    ctrl.add_student("Ioan")

    ctrl.modify_student(1, "Andreea")
    students = list(ctrl.get_all())
    assert students[0].get_name() == "Andreea"
    assert students[1].get_name() == "Ioan"
    assert ctrl.search_student("Andrei") is None
    assert ctrl.search_student("Andreea") == 1

    try:
        ctrl.modify_student(99, "Necunoscut")
        assert False
    except ValueError:
        assert True
    students = list(ctrl.get_all())
    assert len(students) == 2
    assert students[0].get_name() == "Andreea"
    assert students[1].get_name() == "Ioan"


def test_student_ctrl_delete_existing_and_nonexistent():
    repo = RepoStudents()
    ctrl = StudentCtrl(repo)
    ctrl.add_student("Andrei")
    ctrl.add_student("Ioan")

    ctrl.delete_student(2)
    students = list(ctrl.get_all())
    assert len(students) == 1
    assert students[0].get_id() == 1
    assert students[0].get_name() == "Andrei"
    assert ctrl.search_student("Ioan") is None

    try:
        ctrl.delete_student(2)
        assert False
    except ValueError:
        assert True
    try:
        ctrl.delete_student(999)
        assert False
    except ValueError:
        assert True
    assert len(list(ctrl.get_all())) == 1

    ctrl.delete_student(1)
    assert list(ctrl.get_all()) == []