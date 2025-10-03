# interaction.py
# 功能：示範玩家與 AI 互動，包括探索資源與偵測殭屍

from player import Player
from robot_ai import RobotAI

def main_loop():
    player_name = input("請輸入你的名字：")
    player = Player(player_name)
    robot = RobotAI()

    print(f"\n你好，{player_name}！我是你的 AI 生存夥伴。")
    print("你可以輸入：探索 / 偵測 / 玩家狀態 / 機器人狀態 / 雙方狀態 / 退出")

    while True:
        command = input("\n輸入指令：").strip()
        if command == "探索":
            robot.explore_resources(player)
        elif command == "偵測":
            robot.detect_zombies()
        elif command == "玩家狀態":
            player.show_status()
        elif command == "機器人狀態":
            robot.show_status()
        elif command == "雙方狀態":
            player.show_status()
            robot.show_status()
        elif command == "退出":
            print("機器人：結束互動，保持警戒生存！")
            break
        else:
            print("機器人：未知指令，請輸入 正確指令。")

if __name__ == "__main__":
    main_loop()
