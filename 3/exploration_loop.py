# exploration_loop.py
# 功能：玩家與 AI 互動，探索地圖並收集資源

from map_generator import generate_map, print_map
from player_movement import move_player
from ai_navigator import ai_sense_resources

def exploration_game():
    width, height = 5, 5
    game_map = generate_map(width, height)
    player_pos = (0, 0)

    print("末日探索開始！P=玩家, R=資源, Z=殭屍, .=空地")
    print_map(game_map, player_pos)

    while True:
        ai_sense_resources(game_map, player_pos)
        direction = input("輸入移動方向（上/下/左/右，退出結束）：")
        if direction == "退出":
            print("探索結束，保重生存！")
            break
        player_pos = move_player(player_pos, direction, width, height)
        # 檢查是否踩到資源
        x, y = player_pos
        if game_map[y][x] == 2:
            print("你撿到資源！")
            game_map[y][x] = 0
        elif game_map[y][x] == 1:
            print("警告！遇到殭屍！快逃！")
        print_map(game_map, player_pos)

if __name__ == "__main__":
    exploration_game()
