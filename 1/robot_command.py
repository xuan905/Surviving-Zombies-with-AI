# robot_command.py
# 功能：根據使用者指令讓機器人做行動（探索資源、偵測殭屍）
# 目的：學習 if/else 條件判斷與互動控制

import random

def explore_resources():
    resources = ["食物罐頭", "急救包", "水瓶", "電池"]
    found = random.choice(resources)
    print(f"機器人：我在附近找到了 {found}！")

def detect_zombies():
    chance = random.randint(0, 100)
    if chance < 30:
        print("機器人：周圍暫時安全，沒有殭屍靠近。")
    else:
        num = random.randint(1, 5)
        print(f"機器人：警告！偵測到 {num} 隻殭屍靠近！")

def show_status(player_name):
    print(f"機器人：{player_name}，你的狀態良好，能量 100%，背包空間充足。")

def robot_command_loop(player_name):
    print("\n機器人系統啟動，開始互動指令。輸入 '退出' 結束互動。")
    while True:
        command = input("請輸入指令（探索/偵測/狀態）：").strip()
        if command == "探索":
            explore_resources()
        elif command == "偵測":
            detect_zombies()
        elif command == "狀態":
            show_status(player_name)
        elif command == "退出":
            print("機器人：結束互動，保重生存！")
            break
        else:
            print("機器人：未知指令，請輸入 探索 / 偵測 / 狀態 / 退出")

if __name__ == "__main__":
    # 假設玩家名字從 robot_intro.py 取得
    player_name = input("請輸入你的名字：")
    robot_command_loop(player_name)
