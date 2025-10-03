# ai_agent.py
# 功能：定義 AI 行動策略與決策函數

import random

def ai_decide_action(player_hp, nearby_zombies, resources):
    import random
    if player_hp < 50 and resources:
        action = "撿取"
        target = random.choice(resources)
    elif nearby_zombies:
        # 50% 機率攻擊，50% 避開
        if random.random() < 0.5:
            action = "攻擊"
            target = random.choice(nearby_zombies)
        else:
            action = "避開"
            target = None
    else:
        action = "探索"
        target = (random.randint(0,9), random.randint(0,9))
    return action, target

