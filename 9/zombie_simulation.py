# zombie_simulation.py
# 功能：模擬多殭屍移動與威脅提示

from zombie_group import generate_zombies
from threat_analyzer import analyze_threat, predict_attack_direction
import random

def run_simulation(rounds=5, grid_size=10):
    player_pos = [5, 5]  # 玩家初始位置
    zombies = generate_zombies(num=5, grid_size=grid_size)
    print("開始模擬殭屍群體行為分析...")

    for r in range(1, rounds+1):
        print(f"\n=== 回合 {r} ===")
        # 殭屍隨機移動
        for z in zombies:
            z.move_random(grid_size=grid_size)
        analyze_threat(player_pos, zombies)
        attack_dir = predict_attack_direction(zombies)
        print(f"AI 預測殭屍可能集結方向：{attack_dir}")

        # 玩家隨機移動示意
        player_pos[0] += random.randint(-1,1)
        player_pos[1] += random.randint(-1,1)
        player_pos[0] = max(0, min(player_pos[0], grid_size-1))
        player_pos[1] = max(0, min(player_pos[1], grid_size-1))
        print(f"玩家新位置：{player_pos}")

if __name__ == "__main__":
    run_simulation(rounds=5)
