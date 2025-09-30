import random

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32


def conversion_table(start=0, end=100, step=10):
    """Show conversion table from Celsius to Fahrenheit and Kelvin"""
    print("\n--- Conversion Table (Celsius → Fahrenheit, Kelvin) ---")
    print(f"{'Celsius (°C)':<12} {'Fahrenheit (°F)':<16} {'Kelvin (K)':<10}")
    print("-" * 40)

    for c in range(start, end + 1, step):
        f = celsius_to_fahrenheit(c)
        k = celsius_to_kelvin(c)
        print(f"{c:<12} {f:<16.2f} {k:<10.2f}")


def convert_temperature():
    print("\n--- Temperature Converter ---")
    print("You can convert between: Celsius (C), Fahrenheit (F), Kelvin (K)")

    while True:
        try:
            temp = float(input("\nEnter temperature value: "))
            unit = input("Enter unit (C/F/K): ").upper()

            if unit == "C":
                f = celsius_to_fahrenheit(temp)
                k = celsius_to_kelvin(temp)
                print(f"\n{temp} °C = {f:.2f} °F")
                print(f"{temp} °C = {k:.2f} K")

            elif unit == "F":
                c = fahrenheit_to_celsius(temp)
                k = fahrenheit_to_kelvin(temp)
                print(f"\n{temp} °F = {c:.2f} °C")
                print(f"{temp} °F = {k:.2f} K")

            elif unit == "K":
                c = kelvin_to_celsius(temp)
                f = kelvin_to_fahrenheit(temp)
                print(f"\n{temp} K = {c:.2f} °C")
                print(f"{temp} K = {f:.2f} °F")

            else:
                print("Invalid unit! Please use C, F, or K.")
                continue

            show_table = input("\nDo you want to see a Celsius conversion table (0°C–100°C)? (y/n): ").lower()
            if show_table == 'y':
                conversion_table()

        except ValueError:
            print("Invalid input! Please enter a number.")

        again = input("\nDo you want to convert again? (y/n): ").lower()
        if again != 'y':
            print("Exiting Temperature Converter. Goodbye!")
            break


if __name__ == "__main__":
    convert_temperature()
