import pytest


@pytest.mark.parametrize("name,role",[("Srini","DA"),("Vijay","actor"),("Ajith","racer")])
def test_paramter(name,role):
    assert name != None
    assert role == None

