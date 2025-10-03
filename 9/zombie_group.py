# zombie_group.py
# 功能：定義殭屍群體，隨機生成座標

import random

class Zombie:
    def __init__(self, name, x=0, y=0):
        self.name = name
        self.x = x
        self.y = y

    def move_random(self, grid_size=10):
        self.x += random.randint(-1,1)
        self.y += random.randint(-1,1)
        # 限制在地圖範圍內
        self.x = max(0, min(self.x, grid_size-1))
        self.y = max(0, min(self.y, grid_size-1))

def generate_zombies(num=5, grid_size=10):
    zombies = []
    for i in range(num):
        x, y = random.randint(0, grid_size-1), random.randint(0, grid_size-1)
        zombies.append(Zombie(f"殭屍{i+1}", x, y))
    return zombies
