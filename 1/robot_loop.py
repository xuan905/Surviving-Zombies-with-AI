# robot_loop.py
# 功能：進入互動循環，玩家可以多次下指令
# 目的：模擬多次指令操作，測試 AI 互動

import random

# --- 玩家類別 ---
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

# --- 機器人類別 ---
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
        player.backpack.append(found)
        self.task_log.append(f"找到 {found}")
        print(f"機器人：我在附近找到了 {found}，已加入你的背包！")

    def detect_zombies(self):
        chance = random.randint(0, 100)
        if chance < 30:
            print("機器人：周圍暫時安全，沒有殭屍靠近。")
        else:
            num = random.randint(1, 5)
            print(f"機器人：警告！偵測到 {num} 隻殭屍靠近！")

# --- 互動循環 ---
def robot_loop():
    print("嗡嗡…系統啟動中...")
    player_name = input("請輸入你的名字：")
    player = Player(player_name)
    robot = RobotAI()

    print(f"\n你好，{player_name}！我是你的 AI 生存夥伴。")
    print("你可以輸入以下指令：探索 / 偵測 / 玩家狀態 / 機器人狀態 / 雙方狀態 / 退出")

    while True:
        command = input("\n請輸入指令：").strip()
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
    robot_loop()
