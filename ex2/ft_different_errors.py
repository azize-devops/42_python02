def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        1 / 0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        "5" + 5  # type: ignore[operator]
    else:
        print("Operation completed successfully")


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    tests = [(0, ValueError), (1, ZeroDivisionError),
             (2, FileNotFoundError), (3, TypeError)]
    for number, error in tests:
        print(f"Testing operation {number}...")
        try:
            garden_operations(number)
        except error as e:
            print(f"Caught {error.__name__}: {e}")
    print("Testing operation 4...")
    try:
        garden_operations(4)
    except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError) as e:
        print(f"Caught an error: {e}")
    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
