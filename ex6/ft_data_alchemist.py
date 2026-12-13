import random


def main() -> None:
    print("=== Game Data Alchemist ===\n")
    lst: list[str] = ['Alice', 'bob', 'Charlie', 'dylan',
                      'Emma', 'Gregory', 'john', 'kevin', 'Liam']
    lst_capitalize: list[str] = [name.capitalize() for name in lst]
    lst_init_capitalize: list[str] = [
        name
        for name in lst
        if name == name.capitalize()
    ]
    print(f"Initial list of players: {lst}")
    print(f"New list with all names capitalized: {lst_capitalize}")
    print(f"New list of capitalized names only: {lst_init_capitalize}\n")
    dictio: dict[str, int] = {name: random.randint(0, 1000) for name in lst}
    print(f"Score dict: {dictio}")
    print(f"Score average is {round(sum(dictio.values())/len(dictio), 2)}")

    dictio_hight: dict[str, int] = {
        name: dictio[name]
        for name in dictio.keys()
        if sum(dictio[name] < dictio[name_second]
               for name_second in dictio.keys()) < 5
    }
    print(f"High scores: {dictio_hight}")


if __name__ == "__main__":
    main()
