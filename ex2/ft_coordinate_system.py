import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coordinates: str = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        values = coordinates.split(",")
        try:
            if len(values) != 3:
                print("Invalid syntax")
                continue
            return (float(values[0].strip()),
                    float(values[1].strip()),
                    float(values[2].strip()))
        except (ValueError) as error:
            for invalid_value in values:
                try:
                    float(invalid_value.strip())
                except (ValueError):
                    print(f"Error on parameter "
                          f"'{invalid_value.strip()}': {error}")
                    break


def main() -> None:
    print("=== Game Coordinate System ===")

    print("\nGet a first set of coordinates")
    first_pos: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {first_pos}")
    print(
        f"It includes: X={first_pos[0]}, "
        f"Y={first_pos[1]}, Z={first_pos[2]}"
    )
    print("Distance to center: ",
          round(math.sqrt(
                       (first_pos[0]**2) +
                       (first_pos[1]**2) +
                       (first_pos[2]**2)), 4))

    print("\nGet a second set of coordinates")
    second_pos: tuple[float, float, float] = get_player_pos()
    print("Distance between the 2 sets of coordinates: ",
          round(math.sqrt(
                         ((second_pos[0] - first_pos[0])**2) +
                         ((second_pos[1] - first_pos[1])**2) +
                         ((second_pos[2] - first_pos[2])**2)), 4))


if __name__ == "__main__":
    main()
