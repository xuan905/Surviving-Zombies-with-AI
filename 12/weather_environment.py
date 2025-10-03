# weather_environment.py
# 功能：加入天氣與地形影響玩家與殭屍行動

import random

def generate_weather():
    return random.choice(["晴天", "暴雨", "沙塵暴"])

def movement_modifier(weather):
    """返回移動速度調整係數"""
    if weather == "晴天":
        return 1.0
    elif weather == "暴雨":
        return 0.7
    elif weather == "沙塵暴":
        return 0.5
