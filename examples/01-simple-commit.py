# examples/01-simple-commit.py
# This file demonstrates version control concepts from Section 1

def greet(name):
    """A simple greeting function."""
    return f"Hello, {name}! Welcome to GitHub."

# First commit: "Add greet function"
# Second commit: "Add docstring for clarity"
# Third commit: "Add type hints and validation" (if we upgraded it later)
# 
# Each commit is a snapshot. We can see exactly what changed and when.
# This is the power of version control — traceability.

def calculate_age(birth_year, current_year=2026):
    """Calculate age from birth year."""
    return current_year - birth_year

# Real-world example:
# If this function breaks tomorrow, we can:
# 1. Find exactly which commit broke it
# 2. See what changed
# 3. Revert or fix it
# 4. All in Git history

if __name__ == "__main__":
    # Example usage
    print(greet("Kaine"))
    print(f"Age: {calculate_age(2000)}")