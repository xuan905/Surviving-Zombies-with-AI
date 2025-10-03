# ai_inventory.py
# 功能：AI 根據容量和物品價值選擇最佳物品

from item_values import get_item_value

def choose_best_items(inventory_capacity, available_items):
    """
    inventory_capacity: 背包剩餘空間
    available_items: 可撿取物品列表
    """
    # 根據價值排序，選擇最有價值的物品
    sorted_items = sorted(available_items, key=get_item_value, reverse=True)
    selected_items = sorted_items[:inventory_capacity]
    return selected_items
