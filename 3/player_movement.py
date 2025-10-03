# player_movement.py
# 功能：玩家在地圖上移動，更新座標
from map_generator import generate_map, print_map

def move_player(position, direction, width, height):
    x, y = position
    if direction == "上" and y > 0:
        y -= 1
    elif direction == "下" and y < height - 1:
        y += 1
    elif direction == "左" and x > 0:
        x -= 1
    elif direction == "右" and x < width - 1:
        x += 1
    else:
        print("無法移動！")
    return (x, y)

if __name__ == "__main__":
    width, height = 5, 5
    game_map = generate_map(width, height)
    player_pos = (0, 0)
    print_map(game_map, player_pos)

    while True:
        direction = input("輸入移動方向（上/下/左/右，退出結束）：")
        if direction == "退出":
            break
        player_pos = move_player(player_pos, direction, width, height)
        print_map(game_map, player_pos)
