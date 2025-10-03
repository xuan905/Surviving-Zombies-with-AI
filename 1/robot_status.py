# robot_status.py
# 功能：顯示玩家與機器人狀態
# 目的：方便後續戰鬥或資源管理

import random

class Player:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.energy = 100
        self.backpack = []

    def show_status(self):
        print(f"\n玩家狀態：{self.name}")
        print(f"血量：{self.health}%")
        print(f"能量：{self.energy}%")
        if self.backpack:
            print(f"背包物品：{', '.join(self.backpack)}")
        else:
            print("背包物品：空")

class RobotAI:
    def __init__(self):
        self.health = 100
        self.energy = 100
        self.task_log = []

    def show_status(self):
        print("\n機器人狀態：")
        print(f"血量：{self.health}%")
        print(f"能量：{self.energy}%")
        if self.task_log:
            print(f"已完成任務：{', '.join(self.task_log)}")
        else:
            print("已完成任務：無")

def robot_status_loop(player):
    robot = RobotAI()
    print("\n機器人系統啟動，開始查看狀態。輸入 '退出' 結束。")
    while True:
        command = input("\n輸入指令查看狀態（玩家 / 機器人 / 雙方 / 退出）：").strip()
        if command == "玩家":
            player.show_status()
        elif command == "機器人":
            robot.show_status()
        elif command == "雙方":
            player.show_status()
            robot.show_status()
        elif command == "退出":
            print("機器人：結束狀態查看，繼續生存任務！")
            break
        else:
            print("機器人：未知指令，請輸入 玩家 / 機器人 / 雙方 / 退出")

if __name__ == "__main__":
    player_name = input("請輸入你的名字：")
    player = Player(player_name)
    robot_status_loop(player)
