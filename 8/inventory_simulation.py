# inventory_simulation.py
# 功能：模擬玩家撿取物品與 AI 背包管理策略

from inventory import Inventory
from ai_inventory import choose_best_items
import random

# 模擬地圖掉落物品
available_items_pool = ["食物", "水", "藥品", "武器", "裝備"]

def run_simulation():
    backpack = Inventory(capacity=5)
    print("開始模擬背包管理與資源優化...")

    for round_num in range(1, 6):
        print(f"\n回合 {round_num}：")
        # 隨機生成可撿物品
        available_items = random.sample(available_items_pool, 3)
        print(f"地面物品：{available_items}")

        # AI 根據容量和價值選擇物品
        remaining_space = backpack.capacity - len(backpack.items)
        best_items = choose_best_items(remaining_space, available_items)

        for item in best_items:
            backpack.add_item(item)

        backpack.show_inventory()

if __name__ == "__main__":
    run_simulation()
