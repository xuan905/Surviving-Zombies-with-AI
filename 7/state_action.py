# state_action.py
# 功能：定義狀態與可能行動，提供簡單模擬狀態

import random

def get_possible_actions():
    return ["撿取", "移動", "戰鬥"]

def simulate_action_result(action):
    """
    根據行動隨機模擬結果
    """
    if action == "撿取":
        return random.choice(["食物", "水", "武器"])
    elif action == "移動":
        return random.choice(["安全", "遇殭屍"])
    elif action == "戰鬥":
        return random.choice(["成功", "失敗"])
