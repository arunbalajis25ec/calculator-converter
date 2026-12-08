"""Interactive Calculator & Unit Converter (menu-driven CLI)."""


# ---------- Input helpers ----------
def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print("  Invalid number. Please try again.")


def get_choice(valid_choices):
    """Keep asking until the user picks a valid menu option."""
    while True:
        choice = input("Choose an option: ").strip()
        if choice in valid_choices:
            return choice
        print(f"  Please choose one of: {', '.join(valid_choices)}")


# ---------- Arithmetic ----------
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None  # caller shows an error message
    return a / b


# ---------- Conversions ----------
def km_to_miles(km):
    return km * 0.621371


def miles_to_km(miles):
    return miles / 0.621371


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


# ---------- Menus ----------
def show_main_menu():
    print("\n=== Calculator & Unit Converter ===")
    print("1. Arithmetic")
    print("2. Unit conversion")
    print("3. Quit")


def arithmetic_menu():
    print("\n--- Arithmetic ---")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    choice = get_choice(["1", "2", "3", "4"])

    a = get_number("First number: ")
    b = get_number("Second number: ")

    if choice == "1":
        result = add(a, b)
    elif choice == "2":
        result = subtract(a, b)
    elif choice == "3":
        result = multiply(a, b)
    else:
        result = divide(a, b)
        if result is None:
            print("  Error: cannot divide by zero.")
            return

    print(f"Result: {result:g}")


def conversion_menu():
    print("\n--- Unit conversion ---")
    print("1. Kilometres to miles")
    print("2. Miles to kilometres")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    choice = get_choice(["1", "2", "3", "4"])

    value = get_number("Value to convert: ")

    if choice == "1":
        print(f"{value:g} km = {km_to_miles(value):.2f} miles")
    elif choice == "2":
        print(f"{value:g} miles = {miles_to_km(value):.2f} km")
    elif choice == "3":
        print(f"{value:g} C = {celsius_to_fahrenheit(value):.2f} F")
    else:
        print(f"{value:g} F = {fahrenheit_to_celsius(value):.2f} C")


# ---------- Main loop ----------
def main():
    while True:
        show_main_menu()
        choice = get_choice(["1", "2", "3"])

        if choice == "1":
            arithmetic_menu()
        elif choice == "2":
            conversion_menu()
        else:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
