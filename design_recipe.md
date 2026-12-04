# {{PROBLEM}} Function Design Recipe

## 1. Describe the Problem

As an admin
So that I can determine whether a user is old enough
I want to allow them to enter their date of birth as a string in the format `YYYY-MM-DD`.

As an admin
So that under-age users can be denied entry
I want to send a message to any user under the age of 16 saying their access is denied
And telling them their current age and the required age (16).

As an admin
So that old enough users can be granted access
I want to send a message to any user aged 16 or older to say that access has been granted.

## 2. Design the Function Signature

```python
def age_checker(date_of_birth):
    """
    Parameters: 
        date_of_birth: a string in the format YYYY-MM-DD

    Returns: 
        A string granting or denying access

    Side effects: 
        None
    """
    pass 
```

## 3. Create Examples as Tests

```python
"""
Given a date of birth suggesting they're over 16
It returns access granted
"""
age_checker("2000-01-01") => "Access granted!"

"""
Given a date of birth suggesting they are 16
It returns access granted
"""
age_checker("2010-01-01") => "Access granted!"

"""
Given a date of birth suggesting they are under 16
It returns access denied
"""
age_checker("2011-01-01") => "Access denied! You are currently 15 years old and need to be 16 to be granted access."
```

## 4. Implement the Behaviour

```python
from lib.age_checker import *

"""
Given a date of birth suggesting they're over 16
It returns access granted
"""
def test_access_is_granted():
    result = age_checker("2000-01-01")
    assert result == "Access granted!"

"""
Given a date of birth suggesting they are 16
It returns access granted
"""
def test_user_is_16():
    result = age_checker("2010-01-01")
    assert result == "Access granted!"

"""
Given a date of birth suggesting they are under 16
It returns access denied
"""
def test_access_denied():
    result = age_checker("2011-01-01")
    assert result = "Access denied! You are currently 15 years old and need to be 16 to be granted access."
```