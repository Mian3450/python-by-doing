print("=== Temperature Converter ===")
print("Celsius to Fahrenheit")
print()

text = input("Temperature in °C: ")
celsius = float(text)
fahr = celsius * 9 / 5 + 32

print(f"{celsius}°C = {fahr}°F")
