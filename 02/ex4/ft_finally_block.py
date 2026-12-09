class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        Exception.__init__(self, message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        GardenError.__init__(self, message)


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    Vtests : list = ["Tomato", "Lettuce", "Carrots"]
    Itests : list = ["Tomato", "lettuce", "carrots"]
    for label, plants in [("Valid", Vtests), ("Invalid", Itests)]:
        print()
        print(f"Testing {label} plants...")
        print("Opening watering system")
        try:
            for plant_name in plants:
                water_plant(plant_name)
        except PlantError as error:
            print(f"Caught PlantError: {error}")
            print(".. ending tests and returning to main")
            return
        finally:
            print("Closing watering system")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    test_watering_system()
    print()
    print("Cleanup always happens, even with errors!")
