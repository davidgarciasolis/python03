#!/usr/bin/python3
import random


def main() -> None:
    jugadores = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma',
                 'Gregory', 'john', 'kevin', 'Liam']
    jugadores_all_capitalize = [jugador.capitalize() for jugador in jugadores]
    jugadores_only_capitalize = [jugador for jugador in jugadores
                                 if jugador == jugador.capitalize()]
    score_dict = {jugador: random.randint(0, 1000)
                  for jugador in jugadores_all_capitalize}
    score_average = sum(score_dict.values()) / len(score_dict.keys())
    high_score = {jugador: score for jugador, score in score_dict.items()
                  if score > score_average}
    print("=== Game Data Alchemist ===\n")
    print(f"Initial list of player: {jugadores}")
    print(f"New list with all names capitalized: {jugadores_all_capitalize}")
    print(f"New list of capitalized names only: {jugadores_only_capitalize}\n")
    print(f"Score dict: {score_dict}")
    print(f"Score average is {score_average:.2f}")
    print(f"High scores: {high_score}")


if __name__ == "__main__":
    main()
