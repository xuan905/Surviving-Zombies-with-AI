# rare_items.py
# 功能：設計稀有物品、陷阱與獎勵值

import random
from collections import namedtuple

Item = namedtuple("Item", ["x", "y", "name", "value", "is_trap"])

def generate_rare_items(num_items=5, grid_size=10):
    items = []
    for _ in range(num_items):
        name = random.choice(["食物箱", "急救包", "神秘寶箱"])
        value = random.randint(5,20)
        is_trap = random.random() < 0.2  # 20%機率是陷阱
        items.append(Item(random.randint(0,grid_size-1),
                          random.randint(0,grid_size-1),
                          name,
                          value,
                          is_trap))
    return items
