# interaction_loop.py
# 功能：完全數字選擇 + 自動模擬 + 即時 AI 偏好建議

from action_logger import log_action
from behavior_analysis import generate_suggestions
import random

def simulate_random_actions(n=50):
    # 數字選擇對應
    items = {1: "食物", 2: "水", 3: "藥品", 4: "武器"}
    directions = {1: "北方", 2: "南方", 3: "東方", 4: "西方"}
    battle_actions = {1: "攻擊殭屍", 2: "躲避殭屍", 3: "撤退"}

    for _ in range(n):
        choice = random.choice([1, 2, 3])
        if choice == 1:
            action_type = "撿取"
            detail = items[random.randint(1, 4)]
        elif choice == 2:
            action_type = "移動"
            detail = directions[random.randint(1, 4)]
        else:
            action_type = "戰鬥"
            detail = battle_actions[random.randint(1, 3)]
        log_action(action_type, detail)

def action_simulation():
    print("末日生存模擬開始！")
    
    # 先自動模擬 50 次行動
    print("自動模擬 50 次玩家行動...")
    simulate_random_actions(50)
    
    # 數字選擇對應
    items = {1: "食物", 2: "水", 3: "藥品", 4: "武器"}
    directions = {1: "北方", 2: "南方", 3: "東方", 4: "西方"}
    battle_actions = {1: "攻擊殭屍", 2: "躲避殭屍", 3: "撤退"}

    while True:
        print("\n請選擇行動類型：")
        print("1 - 撿取")
        print("2 - 移動")
        print("3 - 戰鬥")
        print("0 - 退出")
        choice = input("輸入數字：")
        
        if choice == "0":
            print("模擬結束，生成偏好建議...")
            break
        elif choice == "1":
            print("選擇物品：1-食物 2-水 3-藥品 4-武器")
            detail_choice = int(input("輸入數字："))
            detail = items.get(detail_choice, "食物")
            action_type = "撿取"
        elif choice == "2":
            print("選擇方向：1-北方 2-南方 3-東方 4-西方")
            detail_choice = int(input("輸入數字："))
            detail = directions.get(detail_choice, "北方")
            action_type = "移動"
        elif choice == "3":
            print("選擇戰鬥行動：1-攻擊殭屍 2-躲避殭屍 3-撤退")
            detail_choice = int(input("輸入數字："))
            detail = battle_actions.get(detail_choice, "攻擊殭屍")
            action_type = "戰鬥"
        else:
            print("無效輸入，請重新選擇")
            continue
        
        log_action(action_type, detail)
        generate_suggestions()

if __name__ == "__main__":
    action_simulation()
