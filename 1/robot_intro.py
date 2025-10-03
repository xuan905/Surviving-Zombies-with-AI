# robot_intro.py
# 功能：讓機器人打招呼並回應使用者名字
# 目的：初次互動，熟悉 AI

def robot_greet():
    print("嗡嗡…系統啟動中...")
    print("你好，我是你的 AI 生存夥伴！")
    
    # 請使用者輸入名字
    player_name = input("請告訴我你的名字：")
    
    # 機器人回應
    print(f"很高興認識你，{player_name}！我會協助你在末日世界中生存。")
    
    # 給使用者簡單指令提示
    print("\n你可以跟我互動，例如輸入：")
    print("1. 探索附近資源")
    print("2. 偵測殭屍位置")
    print("3. 查看我的狀態\n")
    
    return player_name

if __name__ == "__main__":
    name = robot_greet()
