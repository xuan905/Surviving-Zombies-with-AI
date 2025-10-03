# robot_ai.py
# 功能：建立 AI 夥伴類別，管理血量、能量與任務記錄

import random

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

    def explore_resources(self, player):
        resources = ["食物罐頭", "急救包", "水瓶", "電池"]
        found = random.choice(resources)
        player.add_item(found)
        self.task_log.append(f"找到 {found}")
        print(f"機器人：我找到 {found}，已加入你的背包！")

    def detect_zombies(self):
        chance = random.randint(0, 100)
        if chance < 30:
            print("機器人：周圍暫時安全，沒有殭屍靠近。")
        else:
            num = random.randint(1, 5)
            print(f"機器人：警告！偵測到 {num} 隻殭屍靠近！")

if __name__ == "__main__":
    from player import Player
    player = Player("玩家一號")
    robot = RobotAI()
    robot.show_status()
    robot.explore_resources(player)
    robot.detect_zombies()
