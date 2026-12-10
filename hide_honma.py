# -*- coding: utf-8 -*-
"""暫時隱藏 / 恢復 HONMA 全部商品(不刪資料)
2026-12-10:HONMA 官方網路商店關閉中(官網寫 2 月上旬重開),每日同步 202 件
全部讀取失敗,價格庫存無法更新,老闆決定先全部隱藏。

用法:
  python hide_honma.py          # 隱藏,並標記 hiddenReason
  python hide_honma.py unhide   # 只恢復這支腳本隱藏的商品
恢復上架時記得把 honma 加回 .github/workflows/check-prices.yml 的品牌清單。
注意:官網重開後商品網址可能整批更換,恢復前先確認舊連結還能用。
"""
import sys

from sync_stock import load_products, merge_and_save

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

REASON = "honma-shop-closed"


def main():
    unhide = "unhide" in sys.argv[1:]
    cards = [p for p in load_products() if p and p.get("brand") == "HONMA"]
    changed = []
    for p in cards:
        if unhide and p.get("hiddenReason") == REASON:
            p["hidden"] = False
            del p["hiddenReason"]
            changed.append(p)
        elif not unhide and not p.get("hidden"):
            p["hidden"] = True
            p["hiddenReason"] = REASON
            changed.append(p)
    print(f"HONMA 共 {len(cards)} 件,本次{'恢復' if unhide else '隱藏'} {len(changed)} 件")
    if changed:
        merge_and_save(changed)
        print("已寫回 Firebase(含索引)")


if __name__ == "__main__":
    main()
