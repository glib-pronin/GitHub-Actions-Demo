from myapp import add, subtract

def test_add():
    """Test the addition function"""
    assert add(2, 3) == 5

def test_subtract():
    """Test the subtraction function"""
    assert subtract(5, 3) == 2