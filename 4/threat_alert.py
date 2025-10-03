# threat_alert.py
# 功能：根據距離與殭屍數量提示危險等級

def alert_player(threats):
    if not threats:
        print("AI 提示：暫時安全，周圍沒有殭屍靠近。")
    else:
        for pos, distance in threats:
            if distance == 0:
                print(f"警告！殭屍就在你身邊 {pos}！立即行動！")
            elif distance == 1:
                print(f"警告！殭屍非常靠近 {pos}，小心！")
            else:
                print(f"注意！殭屍靠近 {pos}，保持警戒。")

if __name__ == "__main__":
    threats = [((0,0), 1), ((2,2), 2)]
    alert_player(threats)
