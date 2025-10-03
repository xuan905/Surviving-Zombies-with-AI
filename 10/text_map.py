# text_map.py
# 功能：用文字顯示格子地圖、玩家、殭屍、資源

def draw_text_map(grid_size, player_pos, zombies, resources):
    for y in range(grid_size):
        row = ""
        for x in range(grid_size):
            if (x, y) == tuple(player_pos):
                row += "P "  # 玩家
            elif (x, y) in [(z.x, z.y) for z in zombies]:
                row += "Z "  # 殭屍
            elif (x, y) in resources:
                row += "* "  # 資源
            else:
                row += ". "
        print(row)
