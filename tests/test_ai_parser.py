"""0C 負責：AI 解讀層（ai_parser.py）的測試。

這一層不呼叫真的 AI：直接把「AI 可能的回覆」交給 parse_reply()，檢查整理出來的欄位。
上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
"""
import pytest

import ai_parser


# ---------------- 範例（老師提供）----------------
def test_parse_standard_reply():
    result = ai_parser.parse_reply("登記|雨傘|圖書館", "我在圖書館撿到一把傘")
    assert result["action"] == "登記"
    assert result["category"] == "雨傘"


@pytest.mark.parametrize("reply, user_text, field, expected", [
    ("", "隨便說說", "action", "未知"),          # AI 沒回覆
])
def test_parse_reply_fields(reply, user_text, field, expected):
    assert ai_parser.parse_reply(reply, user_text)[field] == expected


# ---------------- 第一輪：請從這裡開始加 ----------------




@pytest.mark.parametrize("text, expected", [
    ("我要認領３號", "我要認領3號"),
    ("認領１２號", "認領12號"),
    ("沒有數字", "沒有數字"),
])
def test_w12_to_halfwidth_digits(text, expected):
    assert ai_parser.to_halfwidth_digits(text) == expected

# ---------------- 第二輪：邊界與錯誤情況 ----------------




# --- 補齊 mutant 邊界測試 (0C) ---
def test_bonus_a1_item_id_from_user_text():
    res = ai_parser.parse_reply("認領|未知|未知", "我要認領3號")
    assert res["item_id"] == 3

def test_bonus_a2_first_category_wins():
    res = ai_parser.parse_reply("查詢|雨傘水壺|圖書館", "找雨傘")
    assert res["category"] == "雨傘"

# --- W12 第二輪：參數化測試 (0C) ---
@pytest.mark.parametrize(
    "ai_reply, user_text, expected_action, expected_category, expected_location",
    [
        ("登記|雨傘|圖書館", "我在圖書館撿到一把黑傘", "登記", "雨傘", "圖書館"),
        ("查詢|水壺|餐廳", "請問餐廳有水壺嗎", "查詢", "水壺", "餐廳"),
        ("認領|未知|未知", "我要認領2號", "認領", "未知", "未知"),
        ("格式完全錯誤的回覆", "你好", "未知", "未知", "未知"),
    ],
)
def test_w12_c2_parse_reply_parametrize(
    ai_reply, user_text, expected_action, expected_category, expected_location
):
    res = ai_parser.parse_reply(ai_reply, user_text)
    assert res["action"] == expected_action
    assert res["category"] == expected_category
    assert res["location"] == expected_location