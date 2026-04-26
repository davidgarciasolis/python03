#!/usr/bin/python3
import math


def get_player_pos() -> tuple[float, float, float]:
    list_float = list()

    while True:
        try:
            response = input("Enter new coordinates as floats "
                             "in format 'x,y,z': ")
            list_string = response.split(",")
            if (len(list_string) == 3):
                for word in list_string:
                    list_float.append(float(word))
                return (list_float[0], list_float[1], list_float[2])
            else:
                raise Exception

        except Exception:
            print("Invalid syntax")


def main() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    coords = get_player_pos()
    print(f"Got a first tuple: {coords}")
    print(f"It includes: X={coords[0]}, Y={coords[1]}, Z={coords[2]}")
    first_set_distance = math.sqrt(coords[0]**2 + coords[1]**2 + coords[2]**2)
    print(f"Distance to center: {round(first_set_distance, 4)}\n")
    print("Get a second set of coordinates")
    second_coords = get_player_pos()
    final_distance = math.sqrt((second_coords[0] - coords[0])**2
                               + (second_coords[1] - coords[1])**2
                               + (second_coords[2] - coords[2])**2)
    print(f"Distance between the 2 sets of coordinates:"
          f"{round(final_distance, 4)}")


if __name__ == "__main__":
    main()
