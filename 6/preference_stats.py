# preference_stats.py
# 功能：統計最常撿取物品與常走方向

import json
from collections import Counter

JSON_FILE = "player_actions.json"

# 讀取紀錄
try:
    with open(JSON_FILE, "r") as f:
        player_actions = json.load(f)
except FileNotFoundError:
    player_actions = []

def most_common_items():
    items = [a['detail'] for a in player_actions if a['type'] == '撿取']
    counter = Counter(items)
    most_common = counter.most_common(3)
    print("最常撿取物品：", most_common)
    return most_common

def most_common_directions():
    moves = [a['detail'] for a in player_actions if a['type'] == '移動']
    counter = Counter(moves)
    most_common = counter.most_common(3)
    print("最常移動方向：", most_common)
    return most_common

if __name__ == "__main__":
    most_common_items()
    most_common_directions()
