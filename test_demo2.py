import pytest

@pytest.mark.smoke

def test_firstProg1():
    msg="Hello"
    assert msg=="Hello"

def test_secondProg2():
    a=5
    b=6
    assert a+1==b