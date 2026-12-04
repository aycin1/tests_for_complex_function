from lib.age_checker import age_checker

def test_access_is_granted():
    result = age_checker("2000-01-01")
    assert result == "Access granted!"

def test_user_is_16():
    result = age_checker("2010-01-01")
    assert result == "Access granted!"

def test_access_denied():
    result = age_checker("2011-01-01")
    assert result == "Access denied! You are currently 15 years old and need to be 16 to be granted access."