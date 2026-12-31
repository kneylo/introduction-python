#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    temp: int = int(temp_str)

    if temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    elif temp < 0:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    return temp


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print("\nInput data is '25'")
    try:
        temperature = input_temperature("25")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    else:
        print(f"Temperature is now {temperature}°C")

    print("\nInput data is 'abc'")
    try:
        temperature = input_temperature("abc")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    else:
        print(f"Temperature is now {temperature}°C")

    print("\nInput data is '100'")
    try:
        temperature = input_temperature("100")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    else:
        print(f"Temperature is now {temperature}°C")

    print("\nInput data is '-50'")
    try:
        temperature = input_temperature("-50")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    else:
        print(f"Temperature is now {temperature}°C")

    print("\nAll tests completed - program didn't crash!")

test_temperature()
