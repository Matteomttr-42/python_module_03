import random


def gen_player_achievements(achievement: list[str]) -> set[str]:
    nb: int = random.randint(0, (len(achievement) - 1))
    player_achievement: list[str] = random.sample(achievement, nb)
    return set(player_achievement)


def main() -> None:
    achievement: list[str] = ['Crafting Genius',
                              'Strategist',
                              'World Savior',
                              'Speed Runner',
                              'Survivor',
                              'Master Explorer',
                              'Treasure Hunter',
                              'Unstoppable',
                              'First Steps',
                              'Collector Supreme',
                              'Untouchable',
                              'Sharp Mind',
                              'Boss Slayer']

    print("=== Achievement Tracker System ===\n")
    alice: set[str] = gen_player_achievements(achievement)
    bob: set[str] = gen_player_achievements(achievement)
    charlie: set[str] = gen_player_achievements(achievement)
    dylan: set[str] = gen_player_achievements(achievement)
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}\n")
    print("All distinct achievements: "
          f"{set.union(alice, bob, charlie, dylan)}\n")
    print("Common achievements: "
          f"{set.intersection(alice, bob, charlie, dylan)}\n")
    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(alice, bob, dylan)}")
    print(f"Only Dylan has: {dylan.difference(alice, bob, charlie)}\n")
    print(f"Alice is missing: {set(achievement).difference(alice)}")
    print(f"Bob is missing: {set(achievement).difference(bob)}")
    print(f"Charlie is missing: {set(achievement).difference(charlie)}")
    print(f"Dylan is missing: {set(achievement).difference(dylan)}")


if __name__ == "__main__":
    main()
