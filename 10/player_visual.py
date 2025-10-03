# player_visual.py
# 功能：更新玩家位置並刷新文字地圖

from text_map import draw_text_map

def move_player(player_pos, direction, grid_size):
    if direction == "上":
        player_pos[1] = max(0, player_pos[1]-1)
    elif direction == "下":
        player_pos[1] = min(grid_size-1, player_pos[1]+1)
    elif direction == "左":
        player_pos[0] = max(0, player_pos[0]-1)
    elif direction == "右":
        player_pos[0] = min(grid_size-1, player_pos[0]+1)
    return player_pos

def update_map(player_pos, zombies, resources, grid_size=10):
    draw_text_map(grid_size, player_pos, zombies, resources)
