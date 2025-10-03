# player_combat.py
# 功能：玩家選擇戰鬥行動並呼叫攻擊函數，撤退安全離開

from combat_utils import attack
from ai_decision import ai_decide

def player_turn(player_hp, zombie_hp):
    action = input("輸入行動（攻擊/撤退）：")
    if action == "攻擊":
        zombie_hp = attack("玩家", 20, "殭屍", zombie_hp)
        return player_hp, zombie_hp, False  # False 表示沒有撤退
    elif action == "撤退":
        print("玩家選擇撤退！成功安全離開戰鬥。")
        return player_hp, zombie_hp, True   # True 表示撤退結束
    else:
        print("未知指令，跳過回合。")
        return player_hp, zombie_hp, False

if __name__ == "__main__":
    player_hp = 50
    zombie_hp = 30
    enemy_count = 1

    while zombie_hp > 0 and player_hp > 0:
        ai_action = ai_decide(player_hp, enemy_count)
        player_hp, zombie_hp, retreated = player_turn(player_hp, zombie_hp)
        if retreated:
            print("戰鬥結束，玩家安全撤離！")
            break
        if zombie_hp > 0:
            player_hp = attack("殭屍", 15, "玩家", player_hp)

    if player_hp <= 0:
        print("玩家被殭屍擊倒！")
    elif zombie_hp <= 0:
        print("殭屍被擊敗，玩家勝利！")
