# Exercise 4: Inheritance Chain


class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def describe(self):
        return (
            f"{self.year} {self.make} "
            f"{self.model}"
        )


class Car(Vehicle):
    def __init__(
        self, make, model,
        year, doors=4,
    ):
        super().__init__(
            make, model, year
        )
        self.doors = doors

    def describe(self):
        base = super().describe()
        return (
            f"{base} ({self.doors}-door)"
        )


class ElectricCar(Car):
    def __init__(
        self, make, model, year,
        battery_kwh, range_km,
        doors=4,
    ):
        super().__init__(
            make, model, year, doors
        )
        self.battery_kwh = battery_kwh
        self.range_km = range_km

    def describe(self):
        base = super().describe()
        return (
            f"{base}\n"
            f"  Battery: "
            f"{self.battery_kwh} kWh, "
            f"Range: {self.range_km} km"
        )


# Tests
v = Vehicle("Toyota", "Camry", 2023)
print(v.describe())

c = Car("Honda", "Civic", 2024)
print(c.describe())

e = ElectricCar(
    "Tesla", "Model 3", 2025,
    battery_kwh=75,
    range_km=450,
)
print(e.describe())
