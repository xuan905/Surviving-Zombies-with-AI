# ai_decision.py
# 功能：AI 根據玩家血量與殭屍數量決定攻擊或撤退

def ai_decide(player_health, enemy_count, threshold=30):
    if player_health < threshold:
        action = "撤退"
    elif enemy_count > 2:
        action = "撤退"
    else:
        action = "攻擊"
    print(f"AI 建議：{action}")
    return action

if __name__ == "__main__":
    ai_decide(50, 1)  # 建議攻擊
    ai_decide(20, 1)  # 建議撤退
    ai_decide(40, 3)  # 建議撤退
