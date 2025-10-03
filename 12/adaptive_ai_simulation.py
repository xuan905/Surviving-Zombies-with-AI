# adaptive_ai_simulation.py
# 功能：模擬 AI 面對進階挑戰，自動調整行動

from ai_agent import ai_decide_action
from advanced_zombies import generate_advanced_zombies, move_zombies
from rare_items import generate_rare_items
from weather_environment import generate_weather, movement_modifier
from survival_metrics import record_survival, final_metrics
import random

def run_adaptive_simulation(rounds=10, grid_size=10):
    player_hp = 100
    player_pos = [5,5]
    zombies = generate_advanced_zombies(5, grid_size)
    resources = generate_rare_items(5, grid_size)

    rounds_survived = 0
    print("開始 AI 進階挑戰自動生存測試...")

    for r in range(1, rounds+1):
        print(f"\n=== 回合 {r} ===")
        weather = generate_weather()
        speed_mod = movement_modifier(weather)
        print(f"天氣狀況：{weather}")

        # AI 行動決策
        action, target = ai_decide_action(player_hp, zombies, resources)
        print(f"AI 行動：{action} -> {target}")

        # 模擬簡單效果
        if action == "避開" and zombies:
            player_hp -= int(random.randint(0,10) * speed_mod)
        elif action == "攻擊" and zombies:
            zombies.pop(random.randint(0,len(zombies)-1))
        elif action == "撿取" and target in resources:
            if target.is_trap:
                print("踩到陷阱！扣血")
                player_hp -= 15
            resources.remove(target)
        elif action == "探索":
            player_pos = [random.randint(0,grid_size-1), random.randint(0,grid_size-1)]

        # 殭屍移動
        zombies = move_zombies(zombies, grid_size)

        record_survival(r, player_hp)
        if player_hp <= 0:
            print("AI 被殭屍擊倒！")
            break
        rounds_survived += 1

    final_metrics(rounds_survived, rounds)

if __name__ == "__main__":
    run_adaptive_simulation()
