import pytest


def test_equal_or_not_equal():
    assert 3 == 3
    
def test_is_instance():
    assert isinstance('asas', str)
    assert not isinstance(123, str)
    
class Student:
    def __init__(self, first_name, last_name, major, years):
        self.first_name = first_name
        self.last_name = last_name
        self.major = major
        self.years = years
        
@pytest.fixture
def default_student():
    return Student('John', 'Doe', 'Math', 3)

def test_person_init(default_student):
    assert default_student.first_name == 'John', 'First name should be: John'
    assert default_student.last_name == 'Doe', 'Last name should be: Doe'
    assert default_student.major == 'Math'
    assert default_student.years == 3
    