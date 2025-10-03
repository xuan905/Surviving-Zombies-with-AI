# threat_analyzer.py
# 功能：分析群體行為，提示玩家可能威脅方向

from distance_utils import distance, is_near

def analyze_threat(player_pos, zombies):
    threats = []
    for zombie in zombies:
        if is_near(player_pos, (zombie.x, zombie.y)):
            threats.append(zombie.name)
    if threats:
        print(f"警告！以下殭屍靠近玩家：{threats}")
    else:
        print("目前安全，沒有殭屍靠近。")

def predict_attack_direction(zombies):
    if not zombies:
        return "無威脅"
    avg_x = sum(z.x for z in zombies)/len(zombies)
    avg_y = sum(z.y for z in zombies)/len(zombies)
    return (round(avg_x), round(avg_y))
