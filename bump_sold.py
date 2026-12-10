# -*- coding: utf-8 -*-
"""把某件商品的「已售」手動加成(extraSoldQty)往上加。

用法:python bump_sold.py <商品id> <目前數字> <增加幾件>
<目前數字> 對不上就什麼都不做,避免重跑時重複累加。
"""
import sys

from sync_stock import load_products, merge_and_save

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")


def main():
    pid, expect, delta = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    p = next((x for x in load_products() if x and x.get("id") == pid), None)
    if p is None:
        sys.exit(f"找不到商品 {pid}")
    current = p.get("extraSoldQty") or 0
    if current != expect:
        sys.exit(f"目前是 {current},不是 {expect},沒有寫入")
    p["extraSoldQty"] = current + delta
    merge_and_save([p])
    print(f"{p['name']}:已售加成 {current} -> {current + delta}")


if __name__ == "__main__":
    main()
