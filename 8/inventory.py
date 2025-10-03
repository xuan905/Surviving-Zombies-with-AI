# inventory.py
# 功能：定義背包類別與容量管理

class Inventory:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.items = []

    def add_item(self, item):
        if len(self.items) < self.capacity:
            self.items.append(item)
            print(f"撿到物品：{item}")
            return True
        else:
            print(f"背包已滿，無法撿取 {item}")
            return False

    def show_inventory(self):
        print(f"背包內容 ({len(self.items)}/{self.capacity})：{self.items}")
