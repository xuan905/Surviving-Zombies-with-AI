# map_generator.py
# 功能：生成簡單地圖並隨機分布資源
# 地圖使用二維列表表示，0=空地, 1=殭屍, 2=資源

import random

def generate_map(width=5, height=5, resource_count=5, zombie_count=3):
    game_map = [[0 for _ in range(width)] for _ in range(height)]

    # 放置資源
    for _ in range(resource_count):
        x, y = random.randint(0, width-1), random.randint(0, height-1)
        game_map[y][x] = 2

    # 放置殭屍
    for _ in range(zombie_count):
        x, y = random.randint(0, width-1), random.randint(0, height-1)
        if game_map[y][x] == 0:
            game_map[y][x] = 1

    return game_map

def print_map(game_map, player_pos=None):
    for y, row in enumerate(game_map):
        row_str = ""
        for x, cell in enumerate(row):
            if player_pos == (x, y):
                row_str += "P "
            elif cell == 0:
                row_str += ". "
            elif cell == 1:
                row_str += "Z "
            elif cell == 2:
                row_str += "R "
        print(row_str)
    print()

if __name__ == "__main__":
    game_map = generate_map()
    print_map(game_map)
