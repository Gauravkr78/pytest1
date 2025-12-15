import pytest

# @pytest.mark.xfail
@pytest.mark.smoke
def test_firstProg():
    print("Hello World")

# @pytest.mark.skip
def test_secondProg():
    print("second Program")


