# inventory.py
# 功能：管理玩家與 AI 的背包物資，增加或使用物品

class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)
        print(f"{item} 已加入背包。")

    def use_item(self, item):
        if item in self.items:
            self.items.remove(item)
            print(f"{item} 已使用。")
        else:
            print(f"背包中沒有 {item}。")

    def show_inventory(self):
        if self.items:
            print(f"背包物品：{', '.join(self.items)}")
        else:
            print("背包物品：空")

if __name__ == "__main__":
    inv = Inventory()
    inv.add_item("水瓶")
    inv.show_inventory()
    inv.use_item("水瓶")
    inv.show_inventory()
