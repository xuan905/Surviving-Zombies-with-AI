# reward_system.py
# 功能：定義獎勵規則與計算函數

def calculate_reward(action, result):
    """
    action: 撿取、移動、戰鬥
    result: 行動結果，例如成功/失敗或具體數值
    """
    reward = 0
    if action == "撿取":
        if result == "食物" or result == "水":
            reward += 5
        else:
            reward += 3
    elif action == "戰鬥":
        if result == "成功":
            reward += 10
        else:
            reward -= 10
    elif action == "移動":
        if result == "安全":
            reward += 2
        else:
            reward -= 5
    return reward
