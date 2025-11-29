from Day05 import string_is_nice_two

def test_string_is_nice_two():
    assert string_is_nice_two("qjhvhtzxzqqjkmpb") == True
    assert string_is_nice_two("xxyxx") == True
    assert string_is_nice_two("uurcxstgmygtbstg") == False
    assert string_is_nice_two("ieodomkazucvgmuy") == False
