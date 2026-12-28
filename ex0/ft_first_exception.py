def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    try:
        print("Input data is '25'")
        temp1 = input_temperature("25")
        print(f"Temperature is now {temp1}°C\n")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")
    try:
        print("Input data is 'abc'")
        temp2 = input_temperature("abc")
        print(f"Temperature is now {temp2}°C\n")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    test_temperature()
