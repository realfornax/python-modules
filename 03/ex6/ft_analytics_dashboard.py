def analytics_dashboard() -> None:
    print("=== Game Analytics Dashboard ===")
    data = {
        'alice': {
            'total_score': 2300,
            'active': True,
            'region': 'north',
            'achievements_count': 3,
            'achievements': ['first_kill', 'level_10', 'treasure_hunter']
            },
        'bob': {
            'total_score': 2100,
            'active': True,
            'region': 'east',
            'achievements_count': 3,
            'achievements': ['first_kill', 'level_10', 'boss_slayer']
            },
        'charlie': {
            'total_score': 1900,
            'active': True,
            'region': 'north',
            'achievements_count': 2,
            'achievements': ['speed_demon', 'level_10']
        },
        'diana': {
            'total_score': 1600,
            'active': False,
            'region': 'central',
            'achievements_count': 1,
            'achievements': ['first_kill']
        },
    }
    print("\n=== List Comprehension Examples ===")
    high_score = [
        k for k in data if data[k]['total_score'] > 2000
    ]
    score_doubled = [
        data[k]['total_score'] * 2 for k in data
    ]
    active_players = [
        k for k in data if data[k]['active'] is True
        ]
    print("High scores (>2000):", high_score)
    print("Score doubled:", score_doubled)
    print("Active players:", active_players)

    print("\n=== Dict Comprehension Examples ===")
    player_scores = {
        k: v['total_score'] for k, v in data.items()
    }
    score_categories = {
        category: sum(1 for v in data.values() if (
            (category == 'high' and v['total_score'] > 2000) or
            (category == 'medium' and 1700 < v['total_score'] < 2000) or
            (category == 'low' and v['total_score'] < 1700)
        ))
        for category in ['high', 'medium', 'low']
    }
    achievements_count = {
        k: v['achievements_count'] for k, v in data.items()
    }
    print("Player scores:", player_scores)
    print("Score categories:", score_categories)
    print("Achievement counts:", achievements_count)

    print("\n=== Set Comprehension Examples ===")
    unique_players = {
        player for player in data.keys()
        }
    unique_achievemnts = {
        unique
        for player in data.values()
        for unique in player['achievements']
    }
    active_regions = {
        player['region'] for player in data.values()
        }
    print("Unique players:", unique_players)
    print("Unique achievements", unique_achievemnts)
    print("Active regions:", active_regions)

    print("\n=== Combined Analysis ===")
    total_players = len(unique_players)
    total_achievements = len(unique_achievemnts)
    total_score = sum(player_scores.values())
    average_score = total_score / total_players
    max_score = max(player_scores.values())
    select_player = [
        name for name, info in data.items()
        if info['total_score'] == max_score
    ][0]
    top_performer = data[select_player]
    print("Total players:", total_players)
    print("Total unique achiements:", total_achievements)
    print("Average score:", average_score)
    print(f"Top performer: "
          f"{select_player} ({top_performer['total_score']} "
          f"points, {top_performer['achievements_count']} achievements)")


if __name__ == "__main__":
    analytics_dashboard()
