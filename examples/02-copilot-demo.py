# examples/02-copilot-demo.py
# This file shows how GitHub Copilot uses context for better suggestions

def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    # Copilot completes this based on the docstring and function name:
    return sum(numbers) / len(numbers) if numbers else 0


def find_duplicates(items):
    """Find duplicate items in a list."""
    # Clear docstring → Copilot suggests a pattern it's seen many times
    seen = set()
    duplicates = []
    for item in items:
        if item in seen:
            duplicates.append(item)
        seen.add(item)
    return duplicates


def validate_email(email):
    """Check if email is valid (simple validation)."""
    # Copilot sees the pattern and suggests typical validation:
    return "@" in email and "." in email.split("@")[1]


# Test functions — Copilot also suggests test patterns
def test_calculate_average():
    """Test the average calculation function."""
    assert calculate_average([1, 2, 3]) == 2.0
    assert calculate_average([]) == 0
    assert calculate_average([5]) == 5.0
    print("✓ Average tests passed")


def test_find_duplicates():
    """Test the duplicate finder function."""
    assert find_duplicates([1, 2, 2, 3]) == [2]
    assert find_duplicates([]) == []
    assert find_duplicates([1, 1, 1]) == [1, 1]
    print("✓ Duplicate tests passed")


def test_validate_email():
    """Test the email validation function."""
    assert validate_email("user@example.com") == True
    assert validate_email("invalid-email") == False
    assert validate_email("test@domain.co.uk") == True
    print("✓ Email validation tests passed")


# Key takeaway:
# Notice how:
# 1. Clear function names (calculate_average, not calc_avg)
# 2. Docstrings explaining intent
# 3. Consistent code style
# ... all help Copilot make better suggestions
#
# This is how AI and humans work best together.

if __name__ == "__main__":
    test_calculate_average()
    test_find_duplicates()
    test_validate_email()
    print("\n✓ All tests passed!")