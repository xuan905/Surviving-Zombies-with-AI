# combat_loop.py
# 功能：模擬多回合戰鬥，AI 與玩家共同決策，支援安全撤退

from combat_utils import attack
from ai_decision import ai_decide

def combat_simulation():
    player_hp = 100
    zombie_hp = 60
    enemy_count = 2

    print("戰鬥開始！玩家與殭屍交戰中…")
    round_num = 1
    while player_hp > 0 and zombie_hp > 0:
        print(f"\n=== 第 {round_num} 回合 ===")
        
        # AI 決策
        ai_action = ai_decide(player_hp, enemy_count)
        
        if ai_action == "攻擊":
            zombie_hp = attack("玩家", 20, "殭屍", zombie_hp)
        else:
            print("AI 建議撤退，玩家選擇安全撤離！")
            print("戰鬥結束，玩家安全撤離！")
            break  # 撤退立即結束戰鬥
        
        # 殭屍攻擊
        if zombie_hp > 0:
            player_hp = attack("殭屍", 15, "玩家", player_hp)
        
        round_num += 1

    # 戰鬥結果
    if player_hp <= 0:
        print("玩家被殭屍擊倒！")
    elif zombie_hp <= 0:
        print("殭屍被擊敗，玩家勝利！")

if __name__ == "__main__":
    combat_simulation()
