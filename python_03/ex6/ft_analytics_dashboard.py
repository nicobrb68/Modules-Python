def main() -> None:

    print("=== Game Analytics Dashboard ===\n")

    data_dict: list[dict] = [
        {
            "name": "alice",
            "score": 2300,
            "achievements": ["first_kill", "healer", "level_10", "1", "2"],
            "categories": "high",
            "region": "central"
        },
        {
            "name": "bob",
            "score": 1800,
            "achievements": ["level_5", "runner", "jumper"],
            "categories": "low",
            "region": "north"
        },
        {
            "name": "charlie",
            "score": 2150,
            "achievements": ["explorer", "healer", "runner",
                             "jumper", "level_5", "1"],
            "categories": "high",
            "region": "east"
        },
        {
            "name": "diana",
            "score": 2050,
            "achievements": ["beginner"],
            "categories": "medium",
            "region": "central"
        },
        {
            "name": "alice",
            "score": 2300,
            "achievements": ["first_kill", "healer", "level_10", "1", "2"],
            "categories": "high",
            "region": "central"
        }
    ]
    print("=== List Comprehension Examples ===")

    high_scorers: list[str] = list({player["name"] for player in
                                   data_dict if player["score"] > 2000})
    print(f"High scorers (>2000): {high_scorers}")
    doubled_scores: list[int] = list({player["score"] * 2
                                      for player in data_dict})
    print(f"Scores doubled: {doubled_scores}")
    active_players: list[str] = list({player["name"] for player in data_dict if
                                     len(player["achievements"]) > 2})
    print(f"Active players: {active_players}")

    print("\n=== Dict Comprehension Examples ===")

    players_scores: dict[str, int] = {player["name"]: player["score"]
                                      for player in data_dict
                                      if len(player["achievements"]) > 2}
    print(f"Player scores: {players_scores}")
    cat: list[str] = ["high" if p["score"] > 2100 else "medium"
                      if p["score"] > 1900 else "low"
                      for p in data_dict]
    score_cat: dict[str, int] = {res: cat.count(res)
                                 for res in ["high", "medium", "low"]}
    print(f"Score categories: {score_cat}")
    count_ach: dict[str, int] = {player["name"]: len(player["achievements"])
                                 for player in data_dict}
    print(f"Achievements counts: {count_ach}")

    print("\n=== Set Comprehension Examples ===")

    unique: set[str] = {player["name"] for player in data_dict}
    print(f"Unique players: {unique}")
    u_ach: set[str] = {ach for player in data_dict
                       for ach in player["achievements"]}
    print(f"Unique achievements: {u_ach}")
    regions: set[str] = {player["region"] for player in data_dict}
    print(f"Actives region: {regions}")

    print("\n=== Combined Analysis ===")

    print(f"Total players: {len(unique)}")
    print(f"Total unique achievements: {len(u_ach)}")
    avg_score: float = sum([p["score"] for p in data_dict]) / len(data_dict)
    print(f"Average score: {avg_score}")
    best: int = max(p["score"] for p in data_dict)
    name_max: str = [p["name"] for p in data_dict if p["score"] == best][0]
    ach_best: int = [len(p["achievements"])
                     for p in data_dict if p["score"] == best][0]
    print(f"Top performer:{name_max} ({best} points, {ach_best} achievements)")


if __name__ == "__main__":
    main()
