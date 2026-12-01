#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
坤元 · KunYuan Genesis V1.0
「至哉坤元，万物资生」的可执行化：万物资生引擎（资生谱系内核）。

定位（诚实声明，不装）：
  - 本模块把"坤元·万物资生"落为资生谱系引擎：
    元种（seed）是唯一无源起点（对应体系锚 Ω₀ 原点）；
    万物（物）只能由已登记的元种或已化生之物按显式规则化生（资生有据）；
    每次化生留痕 append-only，谱系必终止于元种，循环无始即"妄生"驳回；
    全谱系 sha256 封印，篡改现形；safe_mode 只读，封印后禁止化生。
  - 坤元的神话叙事是文化表达；本模块实现的是资生谱系结构，
    不声称大地本身可被代码执行。守理不执象，明道以化形。

依赖：Python >= 3.7 标准库，零第三方依赖
运行： python3 kunyuan_genesis.py
"""

import hashlib
import json
import os
from datetime import datetime

__version__ = "1.0"


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False)


class GenesisError(Exception):
    """资生谱系违规基类。"""


class DuplicateSeedError(GenesisError):
    """元种重名：元种是唯一起点，重名即谱系歧义。"""


class UnbornError(GenesisError):
    """资生无据：从未登记的种/物化生。"""


class CyclicBirthError(GenesisError):
    """循环无始：化生关系成环，谱系无法终止于元种。"""


class TamperError(GenesisError):
    """篡改现形：封印后谱系被私改。"""


class KunYuanGenesis:
    """万物资生引擎：元种注册 → 化生派生 → 谱系回溯 → 封印验签。"""

    def __init__(self, ledger_path: str = None):
        self._seeds = {}        # name -> payload（元种：无源起点）
        self._things = {}       # name -> {"parents": [...], "rule": str, "birth_hash": str}
        self._births = []       # 化生留痕 append-only
        self._seal = None       # 全谱系封印指纹
        self._ledger_path = ledger_path
        if ledger_path and os.path.exists(ledger_path):
            with open(ledger_path, "r", encoding="utf-8") as f:
                state = json.load(f)
            self._seeds = state.get("seeds", {})
            self._things = state.get("things", {})
            self._births = state.get("births", [])
            self._seal = state.get("seal")

    def _flush(self):
        """台账落盘：种/物/留痕/封印全量持久化。"""
        if not self._ledger_path:
            return
        state = {"seeds": self._seeds, "things": self._things,
                 "births": self._births, "seal": self._seal}
        with open(self._ledger_path, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=1)

    # ---------------- 元种注册 ----------------
    def register_seed(self, name: str, payload) -> str:
        """登记元种：唯一无源起点，重名即谱系歧义。"""
        if self._seal is not None:
            raise TamperError("已封印，禁止增补元种；先 verify 再议")
        if name in self._seeds or name in self._things:
            raise DuplicateSeedError("元种重名「%s」：资生起点必须唯一" % name)
        self._seeds[name] = payload
        entry = {"kind": "seed", "name": name,
                 "at": datetime.now().isoformat(timespec="seconds")}
        self._births.append(entry)
        self._flush()
        return _sha("seed|" + name + "|" + _canon(payload))[:16]

    # ---------------- 化生派生 ----------------
    def derive(self, name: str, parents, rule: str) -> str:
        """化生一物：只从已登记的种/物派生，谱系留痕。"""
        if self._seal is not None:
            raise TamperError("已封印，禁止化生；safe_mode 口径同")
        if name in self._seeds or name in self._things:
            raise DuplicateSeedError("物名「%s」已存在：只增不覆盖" % name)
        parents = list(parents)
        if not parents:
            raise UnbornError("化生须有母体：万物不无中生有")
        if name in parents:
            raise CyclicBirthError("「%s」以自身为母体：循环无始" % name)
        for p in parents:
            if p not in self._seeds and p not in self._things:
                raise UnbornError("母体「%s」未登记：资生无据" % p)
        birth_hash = _sha("birth|" + name + "|" + _canon(parents) + "|" + rule)
        self._things[name] = {"parents": parents, "rule": rule,
                              "birth_hash": birth_hash[:16]}
        self._births.append({"kind": "birth", "name": name,
                             "parents": parents,
                             "at": datetime.now().isoformat(timespec="seconds")})
        self._flush()
        return birth_hash[:16]

    # ---------------- 谱系回溯 ----------------
    def lineage(self, name: str) -> list:
        """回溯谱系：必终止于元种；环即妄生。"""
        if name in self._seeds:
            return [name]
        if name not in self._things:
            raise UnbornError("「%s」未登记：无谱系可溯" % name)
        order, stack, on_stack = [], [name], set()
        while stack:
            cur = stack.pop()
            if cur in self._seeds:
                order.append(cur)
                continue
            if cur in on_stack:
                raise CyclicBirthError("谱系成环于「%s」：循环无始" % cur)
            on_stack.add(cur)
            order.append(cur)
            for p in self._things[cur]["parents"]:
                stack.append(p)
        return order

    def births(self) -> list:
        """化生留痕（append-only 只读视图）。"""
        return list(self._births)

    # ---------------- 封印与验签 ----------------
    def _fingerprint(self) -> str:
        return _sha(_canon({"seeds": self._seeds, "things": self._things,
                            "births": self._births}))

    def seal(self) -> str:
        """全谱系封印：封印后私增/私改现形。"""
        self._seal = self._fingerprint()
        self._flush()
        return self._seal[:16]

    def verify(self) -> dict:
        """验签：谱系与封印逐项核对，篡改现形。"""
        if self._seal is None:
            raise TamperError("尚未封印：无签可验")
        ok = self._fingerprint() == self._seal
        return {"ok": ok, "seeds": len(self._seeds),
                "things": len(self._things), "births": len(self._births)}

    def safe_mode(self, on: bool) -> bool:
        """只读安全模式：开启后禁止一切化生与增补。"""
        if on and self._seal is None:
            raise TamperError("safe_mode 须先封印：无封印的只读不设防")
        self._safe = on
        return self._safe

    def is_safe(self) -> bool:
        return getattr(self, "_safe", False)


# ---------------- 自检 ----------------
def _smoke():
    checks = []

    def check(name, ok):
        checks.append((name, ok))

    ky = KunYuanGenesis()
    ky.register_seed("Ω₀", {"origin": True})
    check("元种登记", "Ω₀" in ky._seeds)
    try:
        ky.register_seed("Ω₀", {"origin": True})
        check("元种重名被拒", False)
    except DuplicateSeedError:
        check("元种重名被拒", True)
    ky.derive("两仪", ["Ω₀"], "一生二")
    check("化生留痕", len(ky.births()) == 2)
    try:
        ky.derive("妄物", ["无源"], "无据")
        check("资生无据被拒", False)
    except UnbornError:
        check("资生无据被拒", True)
    check("谱系终止于元种", ky.lineage("两仪")[-1] == "Ω₀")
    ky.seal()
    try:
        ky.derive("封后物", ["Ω₀"], "封后化生")
        check("封印后化生现形", False)
    except TamperError:
        check("封印后化生现形", True)
    check("验签通过", ky.verify()["ok"] is True)

    passed = sum(1 for _, ok in checks if ok)
    print("冒烟测试：%d/%d 通过" % (passed, len(checks)))
    for name, ok in checks:
        print("  %s  %s" % ("PASS" if ok else "FAIL", name))
    return passed == len(checks)


if __name__ == "__main__":
    import sys
    sys.exit(0 if _smoke() else 1)
