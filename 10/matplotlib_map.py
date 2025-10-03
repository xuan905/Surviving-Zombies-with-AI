# matplotlib_map.py
# 功能：用 matplotlib 畫出地圖與動態位置

import matplotlib.pyplot as plt

def draw_plot_map(grid_size, player_pos, zombies, resources):
    plt.figure(figsize=(6,6))
    plt.xlim(-1, grid_size)
    plt.ylim(-1, grid_size)
    plt.grid(True)

    # 畫玩家
    plt.scatter(player_pos[0], player_pos[1], c='blue', s=100, label='玩家')

    # 畫殭屍
    zx = [z.x for z in zombies]
    zy = [z.y for z in zombies]
    plt.scatter(zx, zy, c='red', s=100, label='殭屍')

    # 畫資源
    if resources:
        rx, ry = zip(*resources)
        plt.scatter(rx, ry, c='green', s=100, marker='*', label='資源')

    plt.legend(loc='upper right')
    plt.title("末日生存地圖")
    plt.show()
