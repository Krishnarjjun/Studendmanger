import pytest
from student import add_student, cal_grade


def test_add_student():
    student = add_student("Krishna",76,"101")
    assert student['name'] == "Krishna"
    assert student['marks'] == 76
    assert student['roll'] == "101"

def test_cal_grade():
    assert cal_grade(95) == "A"
    assert cal_grade(80) == "B"
    assert cal_grade(65) == "C"
    assert cal_grade(40) == "D"
def test_missing_student_name():
    with pytest.raises(ValueError):
        add_student("",'101',80)
