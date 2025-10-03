# behavior_analysis.py
# 功能：根據玩家行動紀錄生成統計與建議

import json
from collections import Counter

JSON_FILE = "player_actions.json"

def load_actions():
    try:
        with open(JSON_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def most_common_items():
    player_actions = load_actions()
    items = [a['detail'] for a in player_actions if a['type'] == '撿取']
    counter = Counter(items)
    most_common = counter.most_common(3)
    print("最常撿取物品：", most_common)
    return most_common

def most_common_directions():
    player_actions = load_actions()
    moves = [a['detail'] for a in player_actions if a['type'] == '移動']
    counter = Counter(moves)
    most_common = counter.most_common(3)
    print("最常移動方向：", most_common)
    return most_common

def generate_suggestions():
    items = most_common_items()
    directions = most_common_directions()

    if items:
        print(f"AI 建議：下次優先撿取 {items[0][0]}")
    else:
        print("AI 建議：尚無撿取物品資料")
        
    if directions:
        print(f"AI 建議：探索 {directions[0][0]} 方向，資源較多")
    else:
        print("AI 建議：尚無移動方向資料")

if __name__ == "__main__":
    actions = load_actions()
    if not actions:
        print("尚無玩家行動紀錄，請先執行 action_logger.py 或 interaction_loop.py")
    else:
        generate_suggestions()
