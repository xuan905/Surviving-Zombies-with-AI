# simulation_visual.py
# 功能：模擬玩家與殭屍、資源動態位置顯示

from zombie_group import generate_zombies
from player_visual import move_player, update_map
import random

def run_simulation(rounds=5, grid_size=10):
    from collections import namedtuple
    Zombie = namedtuple('Zombie', ['x','y'])
    player_pos = [5,5]
    zombies = [Zombie(random.randint(0,grid_size-1), random.randint(0,grid_size-1)) for _ in range(5)]
    resources = [(random.randint(0,grid_size-1), random.randint(0,grid_size-1)) for _ in range(3)]

    print("開始模擬末日生存地圖...")
    for r in range(1, rounds+1):
        print(f"\n=== 回合 {r} ===")
        # 隨機移動玩家
        player_pos = move_player(player_pos, random.choice(["上","下","左","右"]), grid_size)

        # 隨機移動殭屍
        zombies = [Zombie(min(max(z.x+random.randint(-1,1),0),grid_size-1),
                          min(max(z.y+random.randint(-1,1),0),grid_size-1)) for z in zombies]

        # 更新文字地圖
        update_map(player_pos, zombies, resources, grid_size)

if __name__ == "__main__":
    run_simulation()
