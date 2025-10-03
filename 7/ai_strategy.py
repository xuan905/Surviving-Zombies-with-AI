# ai_strategy.py
# 功能：AI 根據 reward 選擇最優行動

from state_action import get_possible_actions, simulate_action_result
from reward_system import calculate_reward

def choose_best_action(trials=5):
    """
    模擬多次行動，選擇平均 reward 最高的行動
    """
    actions = get_possible_actions()
    best_action = None
    best_avg_reward = -float("inf")

    for action in actions:
        total_reward = 0
        for _ in range(trials):
            result = simulate_action_result(action)
            total_reward += calculate_reward(action, result)
        avg_reward = total_reward / trials
        # print(f"{action} 平均獎勵: {avg_reward}")
        if avg_reward > best_avg_reward:
            best_avg_reward = avg_reward
            best_action = action
    return best_action
