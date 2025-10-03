# interaction_loop.py
# 功能：模擬玩家移動並觸發殭屍偵測與警告

from distance_utils import manhattan_distance
from zombie_detector import detect_zombies
from threat_alert import alert_player

def zombie_interaction_game():
    width, height = 5, 5
    player_pos = (0, 0)
    zombies = [(2, 2), (4, 4), (1, 1)]

    print("末日危險模擬開始！P=玩家, Z=殭屍")
    print(f"玩家初始位置：{player_pos}")
    print(f"殭屍位置：{zombies}")

    while True:
        # 偵測殭屍威脅
        threats = detect_zombies(player_pos, zombies)
        alert_player(threats)

        # 玩家移動
        move = input("輸入移動方向（上/下/左/右，退出結束）：")
        if move == "退出":
            print("結束模擬，保持警戒生存！")
            break

        x, y = player_pos
        if move == "上" and y > 0:
            y -= 1
        elif move == "下" and y < height - 1:
            y += 1
        elif move == "左" and x > 0:
            x -= 1
        elif move == "右" and x < width - 1:
            x += 1
        else:
            print("無法移動！")
        player_pos = (x, y)
        print(f"玩家移動到：{player_pos}")

if __name__ == "__main__":
    zombie_interaction_game()
