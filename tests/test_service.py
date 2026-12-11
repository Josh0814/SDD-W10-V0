"""0B 負責：商業規則層（service.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：service 的每個函式都回傳 {"ok": ..., "message": ..., "data": ...}，大多只要檢查 ["ok"]。
"""
import pytest

import service


# ---------------- 範例（老師提供）----------------
def test_report_found_normal(db):
    assert service.report_found(db, "雨傘", "圖書館")["ok"] is True


@pytest.mark.parametrize("item_id, claimer, expected_ok", [
    (1, "王小明", True),      # 正常：認領 1 號
    (99, "王小明", False),    # 錯誤：沒有 99 號
])
def test_claim(sample_db, item_id, claimer, expected_ok):
    assert service.claim(sample_db, item_id, claimer)["ok"] is expected_ok


# ---------------- 第一輪：請從這裡開始加 ----------------


# ---------------- 第二輪：邊界與錯誤情況 ----------------
def test_w12_count_waiting(sample_db):
    assert service.count_waiting(sample_db) == 3

# --- 補齊 mutant 邊界測試 (0B) ---
def test_bonus_s1_max_claims_limit(sample_db):
    assert service.claim(sample_db, 1, "王小明")["ok"] is True
    assert service.claim(sample_db, 2, "王小明")["ok"] is True
    assert service.claim(sample_db, 3, "王小明")["ok"] is False

def test_bonus_s2_description_length_limit(db):
    assert service.report_found(db, "水壺", "教室", "藍" * 50)["ok"] is True
    assert service.report_found(db, "水壺", "教室", "藍" * 51)["ok"] is False

def test_bonus_s3_invalid_location_rejected(db):
    assert service.report_found(db, "水壺", "月球")["ok"] is False

# --- W12 第一輪 (0B) ---
def test_w12_c1_count_waiting_after_claim(sample_db):
    service.claim(sample_db, 1, "王小明")
    assert service.count_waiting(sample_db) == 2

# --- W12 第二輪：參數化測試 (0B) ---
@pytest.mark.parametrize(
    "category, location, description, expected_ok",
    [
        ("雨傘", "圖書館", "藍色摺疊傘", True),
        ("水壺", "餐廳", "", True),
        ("不存在的類別", "圖書館", "測試", False),
        ("雨傘", "不存在的地點", "測試", False),
    ],
)
def test_w12_c2_report_found_parametrize(db, category, location, description, expected_ok):
    assert service.report_found(db, category, location, description)["ok"] is expected_ok


@pytest.mark.parametrize(
    "claim_sequence, expected_count",
    [
        ([], 3),
        ([1], 2),
        ([1, 2], 1),
    ],
)
def test_w12_c2_count_waiting_after_claims(sample_db, claim_sequence, expected_count):
    for item_id in claim_sequence:
        service.claim(sample_db, item_id, "王小明")
    assert service.count_waiting(sample_db) == expected_count