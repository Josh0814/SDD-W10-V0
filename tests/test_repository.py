"""0A 負責：資料存取層（repository.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：sample_db 裡有 1 號雨傘（圖書館）、2 號水壺（餐廳）、3 號雨傘（教室）。
"""
import pytest

import repository


# ---------------- 範例（老師提供）----------------
def test_add_item_returns_new_id(db):
    assert repository.add_item(db, "雨傘", "圖書館", "黑傘") == 1


def test_get_item_not_found_returns_none(db):
    assert repository.get_item(db, 99) is None


# ---------------- 第一輪：請從這裡開始加 ----------------
import repository


def test_get_item_sample_db_item_2(sample_db):
    item = repository.get_item(sample_db, 2)
    assert item is not None
    assert item["category"] == "水壺"
    assert item["location"] == "餐廳"
    assert item["status"] == "待認領"


def test_find_items_by_category_umbrella(sample_db):
    items = repository.find_items(sample_db, category="雨傘")
    item_ids = [it["id"] for it in items]
    assert item_ids == [1, 3]


def test_mark_claimed_updates_status(sample_db):
    ok = repository.mark_claimed(sample_db, 1, "王小明")
    assert ok is True
    item = repository.get_item(sample_db, 1)
    assert item["status"] == "已認領"



# ---------------- 第二輪：邊界與錯誤情況 ----------------
def test_w12_category_stats_after_claim(sample_db):
    repository.mark_claimed(sample_db, 1, "小明")
    stats = {s["類別"]: s for s in repository.category_stats(sample_db)}
    assert stats["雨傘"]["總件數"] == 2
    assert stats["雨傘"]["已認領"] == 1
    assert stats["雨傘"]["待認領"] == 1


# --- W12 第二輪：參數化測試 (0A) ---
@pytest.mark.parametrize(
    "item_id, expected_category, expected_location",
    [
        (1, "雨傘", "圖書館"),
        (2, "水壺", "餐廳"),
        (3, "雨傘", "教室"),
    ],
)
def test_w12_c2_get_item_parametrize(sample_db, item_id, expected_category, expected_location):
    item = repository.get_item(sample_db, item_id)
    assert item is not None
    assert item["category"] == expected_category
    assert item["location"] == expected_location


@pytest.mark.parametrize("invalid_id", [0, -1, 999])
def test_w12_c2_get_item_invalid_ids(sample_db, invalid_id):
    assert repository.get_item(sample_db, invalid_id) is None




# --- 補齊 mutant 邊界測試 (0A) ---
def test_bonus_r1_stats_includes_empty_category(sample_db):
    stats = {s["類別"]: s for s in repository.category_stats(sample_db)}
    assert "鑰匙" in stats
    assert stats["鑰匙"]["總件數"] == 0

def test_bonus_r2_find_excludes_claimed(sample_db):
    repository.mark_claimed(sample_db, 1, "王小明")
    ids = [it["id"] for it in repository.find_items(sample_db, category="雨傘")]
    assert 1 not in ids

def test_bonus_r3_cannot_mark_claimed_twice(sample_db):
    assert repository.mark_claimed(sample_db, 1, "王小明") is True
    assert repository.mark_claimed(sample_db, 1, "李小華") is False

