# environment.py
# 功能：模擬地圖、殭屍與資源分布

import random
from collections import namedtuple

Zombie = namedtuple("Zombie", ["x","y"])
Resource = namedtuple("Resource", ["x","y"])

def generate_environment(num_zombies=5, num_resources=3, grid_size=10):
    zombies = [Zombie(random.randint(0,grid_size-1), random.randint(0,grid_size-1)) for _ in range(num_zombies)]
    resources = [Resource(random.randint(0,grid_size-1), random.randint(0,grid_size-1)) for _ in range(num_resources)]
    return zombies, resources

def nearby_zombies(player_pos, zombies, threshold=2):
    return [z for z in zombies if abs(z.x - player_pos[0]) <= threshold and abs(z.y - player_pos[1]) <= threshold]
