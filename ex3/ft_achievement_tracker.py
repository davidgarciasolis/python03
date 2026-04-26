#!/usr/bin/python3
import random


def gen_player_achievements() -> set[str]:
    achievements_pool = [
        "First Blood",
        "Monster Slayer",
        "Treasure Hunter",
        "Speed Runner",
        "Puzzle Master",
        "Secret Finder",
        "Boss Conqueror",
        "Explorer",
        "Collector",
        "Survivor",
        "Sharpshooter",
        "Strategist"
    ]
    number_randon = random.randint(5, 10)
    selected = random.sample(achievements_pool, number_randon)
    return set(selected)


def main() -> None:
    players: dict[str, set[str]] = {}
    all_achievements: set[str] = set()
    commun_achievements: set[str] = set()
    list_player = ("Alice", "Bob", "Charlie", "Dylan")

    print("=== Achievement Tracker System ===\n")
    for player in list_player:
        players.update({player: gen_player_achievements()})
    for player, achievement in players.items():
        print(f"Player {player}: {achievement}")
    print()
    for player, achievement in players.items():
        all_achievements = achievement.union(all_achievements)
    print(f"All distinct achievements: {all_achievements}\n")
    commun_achievements = all_achievements
    for player, achievement in players.items():
        commun_achievements = achievement.intersection(commun_achievements)
    print(f"Common achievement: {commun_achievements}\n")
    for player, achievements in players.items():
        achievemen_others: set[str] = set()

        for other_player, other_achievements in players.items():
            if other_player != player:
                achievemen_others = achievemen_others.union(other_achievements)

        unique = achievements - achievemen_others
        print(f"Only {player} has: {unique}")
    print("")
    for player, achievements in players.items():
        print(f"{player} is missing: {all_achievements - achievements}")


if __name__ == "__main__":
    main()
