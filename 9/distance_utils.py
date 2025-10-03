# distance_utils.py
# 功能：計算玩家與殭屍距離

import math

def distance(p1, p2):
    """
    p1, p2: tuple (x, y)
    """
    return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)

def is_near(player_pos, zombie_pos, threshold=2):
    """
    判斷殭屍是否靠近玩家
    """
    return distance(player_pos, zombie_pos) <= threshold
