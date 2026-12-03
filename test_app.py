
from app import get_students, display_students


def test_get_students():
    students = get_students()

    assert len(students) == 3
    assert students[0][1] == "Rahul"
    assert students[1][1] == "Priya"


def test_display_students():
    output = display_students(get_students())

    assert "Rahul" in output
    assert "Priya" in output
    assert "Bangalore" in output
    assert "Mumbai" in output
