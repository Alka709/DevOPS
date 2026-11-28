from app import add, multiply

def test_add():
    assert add(2, 3) == 5

def test_multiply():
    assert multiply(3, 4) == 12

def test_integration():
    result = add(2, 3)
    final_result = multiply(result, 2)
    assert final_result == 10