# survival_metrics.py
# 功能：計算 AI 生存時間、成功率

def record_survival(round_num, player_hp):
    print(f"回合 {round_num}，AI 血量：{player_hp}")

def final_metrics(rounds_survived, total_rounds):
    success_rate = rounds_survived / total_rounds * 100
    print(f"\nAI 生存回合：{rounds_survived}/{total_rounds}")
    print(f"生存成功率：{success_rate:.2f}%")
