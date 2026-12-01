#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""坤元 CLI：self 六断言自检 + demo 资生演示。"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from kunyuan_genesis import (CyclicBirthError, DuplicateSeedError,
                             KunYuanGenesis, TamperError, UnbornError)


def self_check():
    """六断言：注册契约/资生无据/谱系回溯/封印现形/验签/安全模式。"""
    ky = KunYuanGenesis()
    ky.register_seed("Ω₀", {"origin": True})
    assert "Ω₀" in ky._seeds, "A1 元种登记失败"
    try:
        ky.derive("妄物", ["无源"], "无据")
        raise AssertionError("A2 资生无据未拒")
    except UnbornError:
        pass
    ky.derive("两仪", ["Ω₀"], "一生二")
    assert ky.lineage("两仪")[-1] == "Ω₀", "A3 谱系未终止于元种"
    ky.seal()
    try:
        ky.derive("封后物", ["Ω₀"], "封后化生")
        raise AssertionError("A4 封印后化生未现形")
    except TamperError:
        pass
    assert ky.verify()["ok"] is True, "A5 验签失败"
    assert ky.safe_mode(True) and ky.is_safe(), "A6 安全模式失败"
    print("self 6/6 断言通过")


def demo():
    ky = KunYuanGenesis()
    ky.register_seed("Ω₀", {"origin": True, "note": "元种唯一无源起点"})
    ky.derive("两仪", ["Ω₀"], "一生二")
    ky.derive("四象", ["两仪"], "二生四")
    ky.derive("八卦", ["四象"], "四生八")
    print("谱系回溯（八卦）：", " ← ".join(ky.lineage("八卦")))
    print("化生留痕：", json.dumps([b["name"] for b in ky.births()],
                                   ensure_ascii=False))
    print("封印：", ky.seal())
    print("验签：", ky.verify())
    try:
        ky._things["八卦"]["rule"] = "私改"
        ky.verify()
    except TamperError:
        print("篡改现形：封印后私改已现形")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        self_check()
        if "--with-demo" in sys.argv:
            demo()
