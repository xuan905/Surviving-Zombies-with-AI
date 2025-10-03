# combat_utils.py
# 功能：計算攻擊傷害與更新血量

import random

def attack(attacker_name, attacker_power, defender_name, defender_health):
    damage = random.randint(0, attacker_power)
    defender_health -= damage
    if defender_health < 0:
        defender_health = 0
    print(f"{attacker_name} 攻擊 {defender_name}，造成 {damage} 傷害！")
    print(f"{defender_name} 剩餘血量：{defender_health}")
    return defender_health

if __name__ == "__main__":
    player_hp = 50
    zombie_hp = 30
    zombie_hp = attack("玩家", 20, "殭屍", zombie_hp)
    player_hp = attack("殭屍", 15, "玩家", player_hp)
