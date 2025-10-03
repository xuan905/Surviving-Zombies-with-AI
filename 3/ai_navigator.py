# ai_navigator.py
# 功能：AI 提示玩家附近資源位置
def ai_sense_resources(game_map, player_pos, radius=1):
    x, y = player_pos
    width = len(game_map[0])
    height = len(game_map)
    nearby_resources = []

    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height:
                if game_map[ny][nx] == 2:
                    nearby_resources.append((nx, ny))

    if nearby_resources:
        print(f"AI 提示：附近有資源在 {nearby_resources}")
    else:
        print("AI 提示：附近暫時沒有資源")

if __name__ == "__main__":
    from map_generator import generate_map, print_map
    game_map = generate_map()
    player_pos = (0, 0)
    print_map(game_map, player_pos)
    ai_sense_resources(game_map, player_pos)
