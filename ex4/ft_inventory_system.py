#!/usr/bin/python3
import sys


def main() -> None:
    inventory = dict()
    list_word = list()

    print("=== Inventory System Analysis ===")
    if len(sys.argv) == 1:
        print("Inventory is empty")
    else:
        for word in sys.argv[1:]:
            list_word = word.split(":")
            if len(list_word) == 2:
                try:
                    value = int(list_word[1])
                    if list_word[0] in inventory:
                        print(f"Redundant item '{list_word[0]}' - discarding")
                    else:
                        inventory.update({list_word[0]: value})
                except Exception:
                    print(f"Quantity error for '{list_word[0]}': "
                          f"invalid literal for int() with base 10: "
                          f"'{list_word[1]}'")
        total_values = sum(inventory.values())
        print(f"Got inventory: {inventory}")
        print(f"Item list: {inventory.keys()}")
        print(f"Total quantity of the {len(inventory)} items: {total_values}")
        for key, value in inventory.items():
            print(f"Item {key} represents {(value / total_values * 100):.1f}%")
        max_value = max(inventory.values())
        max_key = max(inventory, key=lambda k: inventory[k])
        min_value = min(inventory.values())
        min_key = min(inventory, key=lambda k: inventory[k])
        print(f"Item most abundant: {max_key} with quantity {max_value}")
        print(f"Item least abundant: {min_key} with quantity {min_value}")
        inventory.update({"magic_item": 1})
        print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
