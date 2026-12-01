#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""坤元资生引擎演示：元种 → 化生 → 谱系 → 封印 → 篡改现形。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kunyuan_genesis import KunYuanGenesis, TamperError


def main():
    ky = KunYuanGenesis()
    ky.register_seed("Ω₀", {"origin": True, "note": "至哉坤元，万物资生之始"})
    ky.derive("两仪", ["Ω₀"], "一生二")
    ky.derive("四象", ["两仪"], "二生四")
    ky.derive("八卦", ["四象"], "四生八")
    print("谱系回溯（八卦）：", " ← ".join(ky.lineage("八卦")))
    print("化生留痕条数：", len(ky.births()))
    print("封印指纹：", ky.seal())
    print("验签：", ky.verify())
    ky._things["八卦"]["rule"] = "私改规则"
    try:
        ky.verify()
    except TamperError:
        print("篡改现形：封印后私改已现形")


if __name__ == "__main__":
    main()
