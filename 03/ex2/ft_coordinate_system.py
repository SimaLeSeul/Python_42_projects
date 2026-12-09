import math


def get_player_pos() -> tuple[float, float, float]:
    b: bool = True
    while b:
        try:
            coordonates: str = input(
                "Enter new coordinates as floats in format 'x,y,z': "
            )
            x, y, z = coordonates.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        try:
            for part in (x, y, z):
                float(part)
            t: tuple[float, float, float] = float(x), float(y), float(z)
            b = False
        except ValueError as error:
            print(f"Error on parameter '{part.strip()}': {error}")
    return t


if __name__ == "__main__":
    try:
        print("=== Game Coordinate System ===")
        print("")
        print("Get a first set of coordinates")
        t1: tuple[float, float, float] = get_player_pos()
        print(f"Got a first tuple: {t1}")
        print(f"It includes: X={t1[0]}, Y={t1[1]}, Z={t1[2]}")
        dist: float = math.sqrt(t1[0] ** 2 + t1[1] ** 2 + t1[2] ** 2)
        print(f"Distance to center: {dist:.4f}")
        print("") 
        print("Get a second set of coordinates")
        t2: tuple[float, float, float] = get_player_pos()
        dist2: float = math.sqrt(
            (t2[0] - t1[0]) ** 2
            + (t2[1] - t1[1]) ** 2
            + (t2[2] - t1[2]) ** 2
        )
        print(f"Distance between the 2 sets of coordinates: {dist2:.4f}")
    except (EOFError, KeyboardInterrupt):
        print("")
        print("Interrupted")
