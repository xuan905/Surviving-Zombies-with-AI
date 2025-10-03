# simulation_loop.py
# 功能：模擬多回合 AI 選擇策略與得分累積

from ai_strategy import choose_best_action
from state_action import simulate_action_result
from reward_system import calculate_reward

def run_simulation(rounds=10):
    total_score = 0
    print("開始模擬 AI 決策與獎勵累積...")
    for r in range(1, rounds+1):
        action = choose_best_action(trials=5)
        result = simulate_action_result(action)
        reward = calculate_reward(action, result)
        total_score += reward
        print(f"回合 {r}: AI 選擇 {action}，結果 {result}，獲得分數 {reward}")
    print(f"模擬結束，AI 總分: {total_score}")

if __name__ == "__main__":
    run_simulation(rounds=10)
