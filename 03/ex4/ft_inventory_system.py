import sys


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = {}
    i: int = 1
    while i < len(sys.argv):
        param: str = sys.argv[i]
        i += 1
        try:
            name, quantity = param.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{param}'")
            continue
        if name == "":
            print(f"Error - invalid parameter '{param}'")
            continue
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            number: int = int(quantity)
        except ValueError as error:
            print(f"Quantity error for '{name}': {error}")
            continue
        if number < 0:
            print(f"Quantity error for '{name}': negative quantity")
            continue
        inventory[name] = number

    print(f"Got inventory: {inventory}")
    if len(inventory) == 0:
        print("Inventory is empty. Usage: python3 ft_inventory_system.py "
              "<item>:<quantity> ...")
        return
    print(f"Item list: {list(inventory.keys())}")
    total: int = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")
    if total <= 0:
        print("Total quantity must be positive to compute percentages")
        return
    for name in inventory:
        percent: float = round(inventory[name] / total * 100, 1)
        print(f"Item {name} represents {percent}%")

    items: list[str] = list(inventory.keys())
    most: str = items[0]
    least: str = items[0]
    for name in inventory:
        if inventory[name] > inventory[most]:
            most = name
        if inventory[name] < inventory[least]:
            least = name
    print(f"Item most abundant: {most} with quantity {inventory[most]}")
    print(f"Item least abundant: {least} with quantity {inventory[least]}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
