# ai_simulation.py
# 功能：多回合模擬 AI 自動生存測試

from ai_agent import ai_decide_action
from environment import generate_environment, nearby_zombies
from survival_metrics import record_survival, final_metrics
import random

def run_ai_simulation(rounds=10, grid_size=10):
    player_hp = 100
    player_pos = [5,5]
    zombies, resources = generate_environment(grid_size=grid_size)

    rounds_survived = 0
    print("開始 AI 自動生存測試...")
    for r in range(1, rounds+1):
        print(f"\n=== 回合 {r} ===")
        near_zombies = nearby_zombies(player_pos, zombies)
        action, target = ai_decide_action(player_hp, near_zombies, resources)

        print(f"AI 行動：{action} -> {target}")

        # 模擬簡單效果
        if action == "避開" and near_zombies:
            player_hp -= random.randint(0,10)
        elif action == "攻擊" and near_zombies:
            zombies.pop(random.randint(0,len(zombies)-1))
        elif action == "撿取" and target in resources:
            resources.remove(target)
        elif action == "探索":
            player_pos = [random.randint(0,grid_size-1), random.randint(0,grid_size-1)]

        record_survival(r, player_hp)
        if player_hp <= 0:
            print("AI 被殭屍擊倒！")
            break
        rounds_survived += 1

    final_metrics(rounds_survived, rounds)

if __name__ == "__main__":
    run_ai_simulation(rounds=10)
