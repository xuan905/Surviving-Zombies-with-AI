# zombie_detector.py
# 功能：偵測玩家周圍殭屍，給出警告

from distance_utils import manhattan_distance

def detect_zombies(player_pos, zombies, alert_distance=2):
    threats = []
    for z_pos in zombies:
        distance = manhattan_distance(player_pos, z_pos)
        if distance <= alert_distance:
            threats.append((z_pos, distance))
    return threats

if __name__ == "__main__":
    player_pos = (1, 1)
    zombies = [(0, 0), (2, 2), (4, 4)]
    threats = detect_zombies(player_pos, zombies)
    print("偵測到的威脅：", threats)
