# advanced_zombies.py
# 功能：定義多種殭屍類型及行動模式

import random
from collections import namedtuple

Zombie = namedtuple("Zombie", ["x", "y", "type", "speed", "damage"])

def generate_advanced_zombies(num_zombies=5, grid_size=10):
    zombies = []
    for _ in range(num_zombies):
        z_type = random.choice(["快跑殭屍", "重裝殭屍", "普通殭屍"])
        speed = {"快跑殭屍":2, "重裝殭屍":1, "普通殭屍":1}[z_type]
        damage = {"快跑殭屍":10, "重裝殭屍":20, "普通殭屍":15}[z_type]
        zombies.append(Zombie(random.randint(0,grid_size-1),
                              random.randint(0,grid_size-1),
                              z_type,
                              speed,
                              damage))
    return zombies

def move_zombies(zombies, grid_size):
    new_positions = []
    for z in zombies:
        dx = random.randint(-z.speed, z.speed)
        dy = random.randint(-z.speed, z.speed)
        new_x = min(max(z.x + dx,0), grid_size-1)
        new_y = min(max(z.y + dy,0), grid_size-1)
        new_positions.append(Zombie(new_x, new_y, z.type, z.speed, z.damage))
    return new_positions
