import sys


def parsing() -> dict[str, int]:
    tmp_keys: str = ""
    tmp_value: str = ""
    new_dict: dict[str, int] = {}
    for argv in sys.argv[1:]:
        try:
            lst: list[str] = argv.split(":")
            if (len(lst) > 2 or len(lst) < 2):
                print(f"Error - invalid parameter '{argv}'")
                continue
            tmp_keys = lst[0]
            tmp_value = lst[1]
            if (tmp_keys in new_dict.keys()):
                print(f"Redundant item '{tmp_keys}' - discarding")
                continue
            new_dict.update({tmp_keys: int(tmp_value)})
        except (ValueError) as error:
            print(f"Quantity error for '{tmp_keys}': {error}")
    return new_dict


def main() -> None:
    print("=== Inventory System Analysis ===\n")

    if (len(sys.argv) < 2):
        print(f"Bag is empty...")
        return
    inv: dict[str, int] = parsing()
    print(f"Got inventory: {inv}")
    print(f"Item list: {inv.keys()}")
    print(f"Total quantity of the {len(inv.keys())}"
          f" items: {sum(inv.values())}")
    for item in inv.keys():
        print(f"Item {item} represents "
              f"{round((inv[item]/sum(inv.values()) * 100), 1)}%")

    best: str = None
    first: bool = True
    for keys in inv.keys():
        if first or inv[keys] > inv[best]:
            best = keys
            first = False
    print(f"Item most abundant: {best} with quantity {inv[best]}")

    best = None
    first = True
    for keys in inv.keys():
        if first or inv[keys] < inv[best]:
            best = keys
            first = False
    print(f"Item most abundant: {best} with quantity {inv[best]}")
    inv.update({'magic_item': 1})
    print(f"Updated inventory: {inv}")


if __name__ == "__main__":
    main()
