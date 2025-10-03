# player.py
# 功能：建立玩家類別，管理血量、能量、背包及行動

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

    def add_item(self, item):
        self.backpack.append(item)
        print(f"{item} 已加入背包。")

    def use_item(self, item):
        if item in self.backpack:
            self.backpack.remove(item)
            print(f"{item} 已使用。")
        else:
            print(f"背包中沒有 {item}。")

if __name__ == "__main__":
    player = Player("玩家一號")
    player.show_status()
    player.add_item("食物罐頭")
    player.use_item("食物罐頭")
