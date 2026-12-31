#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print("\nInput data is '25'")
    try:
        temperature = input_temperature("25")
    except ValueError as e:
        print(e)
    else:
        print(f"Temperature is now {temperature}")

    print("\nInput data is 'abc'")
    try:
        temperature = input_temperature("abc")
    except ValueError as e:
        print(e)
    else:
        print(f"Temperature is now {temperature}°C")
    print("\nAll tests completed - program didn't crash!")

test_temperature()  