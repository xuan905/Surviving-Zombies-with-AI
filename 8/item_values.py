# item_values.py
# 功能：設定物品價值與優先級

ITEM_VALUES = {
    "食物": 10,
    "水": 8,
    "藥品": 7,
    "武器": 5,
    "裝備": 4
}

def get_item_value(item_name):
    return ITEM_VALUES.get(item_name, 1)
