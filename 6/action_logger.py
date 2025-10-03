# action_logger.py
# 功能：紀錄玩家行動並存成 JSON，並自動模擬 50 次動作

import json
import os
import random

JSON_FILE = "player_actions.json"

# 先讀取既有紀錄，如果沒有則初始化空列表
if os.path.exists(JSON_FILE):
    with open(JSON_FILE, "r") as f:
        player_actions = json.load(f)
else:
    player_actions = []

# 定義可能的行動與細節
action_types = ["撿取", "移動", "戰鬥"]
items = ["食物", "水", "藥品", "武器"]
directions = ["北方", "南方", "東方", "西方"]
battle_actions = ["攻擊殭屍", "躲避殭屍", "撤退"]

def log_action(action_type, detail):
    player_actions.append({'type': action_type, 'detail': detail})
    print(f"紀錄行動：{action_type} -> {detail}")
    with open(JSON_FILE, "w") as f:
        json.dump(player_actions, f, indent=2)

# 自動模擬 50 次行動
for i in range(50):
    action = random.choice(action_types)
    if action == "撿取":
        detail = random.choice(items)
    elif action == "移動":
        detail = random.choice(directions)
    else:
        detail = random.choice(battle_actions)
    log_action(action, detail)

print(f"模擬完成，共模擬 {len(player_actions)} 次行動")
