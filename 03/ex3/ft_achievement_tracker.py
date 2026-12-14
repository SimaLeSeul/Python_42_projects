import random

ACHIEVEMENTS: list[str] = [
    "First Steps", "Boss Slayer", "Speed Runner", "Treasure Hunter",
    "Master Explorer", "Crafting Genius", "World Savior", "Untouchable",
    "Strategist", "Survivor", "Sharp Mind", "Collector Supreme",
    "Unstoppable", "Hidden Path Finder", "Dragon Tamer", "Night Owl",
    "Lucky Shot", "Pacifist", "Speed Demon", "Gold Hoarder",
    "Monster Hunter", "Puzzle Master", "Lone Wolf", "Team Player",
    "Sky Diver", "Deep Diver", "Iron Will", "Quick Learner",
    "Legend", "Completionist", "Beast Master", "Shadow Walker",
    "Fire Starter", "Ice Breaker", "Storm Chaser", "Bounty Hunter",
    "Archmage", "Blacksmith", "Merchant King", "Pathfinder",
    "Sharpshooter", "Guardian", "Champion", "Explorer of Ruins",
    "Relic Seeker", "Night Stalker", "Fearless", "Marathoner",
    "Perfectionist", "Grand Master",
]


def gen_player_achievements() -> set[str]:
    count: int = random.randint(23, 27)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    print("=== Achievement Tracker System ===")
    print("")
    alice: set[str] = gen_player_achievements()
    bob: set[str] = gen_player_achievements()
    charlie: set[str] = gen_player_achievements()
    dylan: set[str] = gen_player_achievements()
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    print("")

    distinct: set[str] = alice.union(bob, charlie, dylan)
    print(f"All distinct achievements: {distinct}")
    print("")

    common: set[str] = alice.intersection(bob, charlie, dylan)
    print(f"Common achievements: {common}")
    print("")

    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(alice, bob, dylan)}")
    print(f"Only Dylan has: {dylan.difference(alice, bob, charlie)}")
    print("")

    all_achievements: set[str] = set(ACHIEVEMENTS)
    print(f"Alice is missing: {all_achievements.difference(alice)}")
    print(f"Bob is missing: {all_achievements.difference(bob)}")
    print(f"Charlie is missing: {all_achievements.difference(charlie)}")
    print(f"Dylan is missing: {all_achievements.difference(dylan)}")


if __name__ == "__main__":
    main()
