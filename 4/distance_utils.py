# distance_utils.py
# 功能：計算玩家與殭屍的距離
# 可使用曼哈頓距離 (格子遊戲) 或歐幾里得距離 (精確距離)

def manhattan_distance(pos1, pos2):
    x1, y1 = pos1
    x2, y2 = pos2
    return abs(x1 - x2) + abs(y1 - y2)

def euclidean_distance(pos1, pos2):
    x1, y1 = pos1
    x2, y2 = pos2
    return ((x1 - x2)**2 + (y1 - y2)**2) ** 0.5

if __name__ == "__main__":
    player_pos = (0, 0)
    zombie_pos = (2, 3)
    print("曼哈頓距離：", manhattan_distance(player_pos, zombie_pos))
    print("歐幾里得距離：", euclidean_distance(player_pos, zombie_pos))
